"""Offline teaching fixtures for domain tests. No network or application data."""
from concurrent.futures import ThreadPoolExecutor
from itertools import permutations
from pathlib import Path
import json
import sqlite3
import tempfile
import threading
import unittest

def reserve(path, key, qty, barrier=None):
    """One product, one tenant. Scope keys to the principal in real services."""
    if type(qty) is not int or not 1 <= qty <= 100:
        return "invalid"
    # Single-product contract. Include every material field in a real intent.
    intent = json.dumps({"sku":"sample","units":qty},sort_keys=True,separators=(",",":"))
    db = sqlite3.connect(path, timeout=5)
    try:
        if barrier:
            barrier.wait(timeout=5)
        with db:
            db.execute("BEGIN IMMEDIATE")
            old = db.execute("SELECT fingerprint FROM orders WHERE intent=?", (key,)).fetchone()
            if old:
                return "replay" if old[0] == intent else "conflict"
            changed = db.execute("UPDATE inventory SET units=units-? WHERE units>=?",(qty,qty))
            if not changed.rowcount:
                return "empty"
            db.execute("INSERT INTO orders VALUES (?,?,?)", (key,qty,intent))
            return "accepted"
    finally:
        db.close()

class DomainTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name)/"test.db"
        self.db = sqlite3.connect(self.path)
        self.addCleanup(self.db.close)
        self.db.executescript("""
            CREATE TABLE inventory(units INTEGER NOT NULL CHECK(units>=0));
            INSERT INTO inventory VALUES (1);
            CREATE TABLE orders(intent TEXT PRIMARY KEY NOT NULL, units INTEGER NOT NULL, fingerprint TEXT NOT NULL);
        """)

    def state(self):
        return self.db.execute("SELECT units,(SELECT count(*) FROM orders) FROM inventory").fetchone()

    def test_race(self):
        gate = threading.Barrier(2)
        with ThreadPoolExecutor(max_workers=2) as pool:
            results = list(pool.map(lambda k:reserve(self.path,k,1,gate),['a','b']))
        self.assertCountEqual(results,['accepted','empty'])
        self.assertEqual(self.state(),(0,1))

    def test_retry(self):
        for qty in [True, 0, -1, 101, 1.1]:
            self.assertEqual(reserve(self.path,'a',qty),'invalid')
        self.assertEqual(reserve(self.path,'a',1),'accepted')
        self.assertEqual(reserve(self.path,'a',1),'replay')
        self.assertEqual(reserve(self.path,'a',2),'conflict')
        self.assertEqual(self.state(),(0,1))

    def test_invalid_replays(self):
        self.assertEqual(reserve(self.path,'k',1),'accepted')
        for qty in [True, False, 1.0, '1', 0, -1, 101, None]:
            self.assertEqual(reserve(self.path,'k',qty),'invalid')
        self.assertEqual(self.state(),(0,1))

    def test_parallel_variants(self):
        for keys,qtys,expected,state in [
            (['k','k'],[1,1],['accepted','replay'],(2,1)),
            (['k','k'],[1,2],['accepted','conflict'],None),
            (['a','b'],[1,1],['accepted','accepted'],(1,2))]:
            with self.db:
                self.db.execute('DELETE FROM orders')
                self.db.execute('UPDATE inventory SET units=3')
            gate = threading.Barrier(2)
            with ThreadPoolExecutor(max_workers=2) as pool:
                got = list(pool.map(lambda k,q:reserve(self.path,k,q,gate),keys,qtys))
            self.assertCountEqual(got,expected)
            self.assertEqual(self.state(),state or (3-qtys[got.index('accepted')],1))

    def test_failure_rolls_back(self):
        self.db.execute("""CREATE TRIGGER fail BEFORE INSERT ON orders
                           BEGIN SELECT RAISE(ABORT, 'fixture interruption'); END""")
        with self.assertRaisesRegex(sqlite3.IntegrityError,'fixture interruption'):
            reserve(self.path,'a',1)
        self.assertEqual(self.state(),(1,0))

    def test_order_independence(self):
        # Only the winning intent can replay. Losing attempts leave no order.
        for seq in set(permutations(['a','a','b'])):
            with self.subTest(sequence=seq):
                with self.db:
                    self.db.execute("DELETE FROM orders")
                    self.db.execute("UPDATE inventory SET units=1")
                results=[reserve(self.path,k,1) for k in seq]
                self.assertEqual(results.count('accepted'),1)
                self.assertEqual(results.count('replay'),int(seq[0]=='a'))
                self.assertEqual(results.count('empty'),1 if seq[0]=='a' else 2)
                self.assertEqual(self.state(),(0,1))

if __name__ == '__main__':
    unittest.main(verbosity=2)
