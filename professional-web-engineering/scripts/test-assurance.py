"""Synthetic contract, privacy, authorization and recovery exercises. No services."""
import unittest


def export_allowed(session, membership, tenant, version):
    return (session == (tenant, version) and
            membership.get(tenant) == (version, "admin"))


def reconcile(consent, removed, restored, queued):
    visible = set(restored) - removed
    return visible, [who for who in queued if who in visible and consent.get(who) is True]


def payment(status, cancelled=False, refund=False, hold=False,
            authorized=False, reacquired=False):
    if refund:
        return "reconcile-refund"
    if status == "paid":
        if cancelled or not (hold or (authorized and reacquired)):
            return "compensate"
        return "fulfill"
    if status == "failed":
        return "closed" if cancelled else "require-new-hold-and-intent"
    return "wait"


class Assurance(unittest.TestCase):
    def test_revocation(self):
        membership = {"a":(1,"admin"),"b":(1,"admin")}
        session = ("a",1)
        self.assertTrue(export_allowed(session,membership,"a",1))
        self.assertFalse(export_allowed(session,membership,"b",1))
        membership["a"] = (2,"member")
        self.assertFalse(export_allowed(session,membership,"a",1))
        self.assertFalse(export_allowed(("a",2),membership,"a",2))

    def test_restore_and_withdrawal(self):
        consent = {"a":True,"b":False,"c":True}
        visible, sent = reconcile(consent,{"c"},{"a","b","c","d"},["a","b","c","d"])
        self.assertEqual(sent,["a"])
        self.assertEqual(visible,{"a","b","d"})
        self.assertEqual(reconcile(consent,{"c"},visible,sent),(visible,sent))

    def test_payment_precedence(self):
        self.assertEqual(payment("pending"),"wait")
        self.assertEqual(payment("failed"),"require-new-hold-and-intent")
        self.assertEqual(payment("paid",hold=True),"fulfill")
        self.assertEqual(payment("paid",reacquired=True),"compensate")
        self.assertEqual(payment("paid",authorized=True,reacquired=True),"fulfill")
        self.assertEqual(payment("paid",True,False,False,True,True),"compensate")
        self.assertEqual(payment("paid",True,True,True),"reconcile-refund")

    def test_response_contract(self):
        def consumer(row):
            if type(row.get("units")) is not int or row["units"] <= 0:
                raise ValueError("units")
            return row["units"]
        for row in ({"units":1},{"units":1,"new":"optional"}):
            self.assertEqual(consumer(row),1)
        for row in ({},{"units":True},{"units":"1"}):
            with self.assertRaises(ValueError):
                consumer(row)

    def test_bounded_queue_recovery(self):
        # Logical ticks and synthetic work, no clock, network or external load.
        for arrivals in ([2]*5, [1,2,3,4,5], [1,9,1], [2]*200):
            queue, done, rejected = [], set(), 0
            for tick, count in enumerate(list(arrivals)+[0]*4):
                for i in range(count):
                    if len(queue) < 6:
                        queue.append((tick,i))
                    else:
                        rejected += 1
                if tick != 2:
                    for _ in range(min(2,len(queue))):
                        done.add(queue.pop(0))
            self.assertFalse(queue)
            self.assertEqual(len(done)+rejected,sum(arrivals))
            self.assertEqual(rejected>0,max(arrivals)>2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
