"""Exercise browser smoke checks using disposable loopback pages, no real project."""
from pathlib import Path
import http.server, json, subprocess, tempfile, threading
SCRIPT = Path(__file__).with_name('project-quality-checks.cjs').resolve()
class Receiver(http.server.BaseHTTPRequestHandler):
    def log_message(self,*args):
        pass
    def do_GET(self):
        self.server.hits+=1
        self.send_response(200)
        self.end_headers()

class Fixture(http.server.BaseHTTPRequestHandler):
    def log_message(self,*args):
        pass
    def do_GET(self):
        other='127.0.0.1:'+str(self.server.other.server_port)
        if self.path in ('/local','/jump','/chain'):
            self.send_response(302)
            self.send_header('Location',{'/local':'/good','/chain':'/jump','/jump':'http://'+other+'/denied'}[self.path])
            self.end_headers()
            return
        if self.path=='/drop':
            self.close_connection=True
            return
        html = """<!doctype html><html lang="bn"><meta charset="utf-8">
        <title>নোটিশ</title><main><h1>পরীক্ষার সময়সূচি</h1>
        <button>ক্লাস বেছে নিন</button></main>"""
        if self.path=='/asset':
            self.send_response(307)
            self.send_header('Location','/code')
            self.end_headers()
            return
        if self.path=='/code':
            self.send_response(200)
            self.send_header('Content-Type','text/javascript')
            self.end_headers()
            self.wfile.write(b"document.title='Loaded'")
            return
        if self.path=='/good':
            html+='<script>document.title=""</script><script src="/asset"></script>'
        if self.path=='/fonts':
            html += '''<script>Object.defineProperty(document, "fonts", {value:{
              status:"loaded", ready:new Promise(()=>{})
            }})</script>'''
        if self.path=='/network':
            html+=f'''<img src="http://{other}/direct"><img src="/chain">
                <script>new WebSocket("ws://{other}/socket");
                fetch('/jump',{{mode:'no-cors'}}).catch(()=>{{}});
                console.error("fixture");throw Error("fixture")</script>
                <img src="/drop">'''
        if self.path == '/bad':
            html += '<img src="/missing" width="1800" height="10" style="min-width:1800px">'
        self.send_response(404 if self.path == '/missing' else 200)
        self.send_header('Content-Type','text/html')
        self.end_headers()
        self.wfile.write(html.encode())
def check(condition, msg):
    if not condition:
        raise RuntimeError(msg)
def run():
    with http.server.ThreadingHTTPServer(('127.0.0.1',0),Receiver) as other, \
         http.server.ThreadingHTTPServer(('127.0.0.1',0),Fixture) as server, tempfile.TemporaryDirectory() as root:
        other.hits=0
        server.other=other
        threading.Thread(target=other.serve_forever,daemon=True).start()
        threading.Thread(target=server.serve_forever,daemon=True).start()
        url = 'http://127.0.0.1:'+str(server.server_port)
        def test(route,expected):
            folder = Path(root) / route
            target = 'https://example.invalid/' if route=='remote' else url+'/'+route
            result = subprocess.run(['node',str(SCRIPT),target,str(folder)],timeout=120,capture_output=True,text=True)
            check(result.returncode==expected,(route,result.stdout,result.stderr))
            if expected==2 and route!='fonts':
                if route=='jump':
                    check('page.goto' in result.stderr,result.stderr)
                    return
                check(not folder.exists() and 'loopback' in result.stderr,'URL guard')
                return
            rows=json.loads((folder/'report.json').read_text())
            check([r['width'] for r in rows]==[320,390,768,1440,390],'viewport list')
            check(rows[-1]['reducedMotion']=='reduce','reduced motion')
            for row in rows:
                check((folder/row['screenshot']).stat().st_size>256,'empty capture')
                if route=='fonts':
                    check(row['checks']['fontsTimedOut'] and 'fontsTimedOut' in row['findings'],row)
                elif route=='network':
                    c=row['checks']
                    check(c['blocked']>=3 and c['sockets'] and c['failedRequests']>=4 and c['errors'] and c['consoleErrors'],row)
                elif expected==1:
                    check({'overflowPx','missingAlt','brokenImages','badResponses'}<=set(row['findings']),row)
                else:
                    check(not row['findings'],row)
        try:
            for name,status in [('good',0),('bad',1),('remote',2),('local',0),('network',1),('jump',2),('fonts',2)]:
                test(name,status)
                check(other.hits==0,'prohibited listener received a request')
                print('PASS',name,'second-origin hits',other.hits,flush=True)
        finally:
            server.shutdown()
            other.shutdown()
if __name__=='__main__':
    run()
