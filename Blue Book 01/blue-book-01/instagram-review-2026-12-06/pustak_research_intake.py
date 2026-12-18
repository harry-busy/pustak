from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
import json, urllib.parse, secrets, datetime, os
from update_pustak_followers import OUT,publish

TOKEN=secrets.token_urlsafe(24)
PAGE='''<!doctype html><meta name="viewport" content="width=device-width"><title>Pustak local research intake</title><style>body{font:16px system-ui;max-width:900px;margin:40px auto;padding:20px}textarea{width:100%;height:380px}button{padding:15px;background:#173ecb;color:white;border:0;border-radius:10px}</style><h1>Pustak local research intake</h1><p>Saves public research evidence and validated profile updates to the existing gallery. Review choices are stored separately and retained.</p><form method="post"><input type="hidden" name="token" value="TOKEN"><label>Public research JSON<textarea name="payload" aria-label="Public research JSON"></textarea></label><p><button>Save research and refresh gallery</button></form>'''.replace('TOKEN',TOKEN)

class Handler(BaseHTTPRequestHandler):
    def send(self,code,text):
        self.send_response(code);self.send_header('Content-Type','text/html; charset=utf-8');self.end_headers();self.wfile.write(text.encode('utf-8'))
    def do_GET(self):
        if self.path!='/':return self.send(404,'Not found')
        self.send(200,PAGE)
    def do_POST(self):
        if self.path!='/':return self.send(404,'Not found')
        origin=self.headers.get('Origin','')
        if origin!='http://127.0.0.1:8767':return self.send(403,'Origin rejected')
        size=int(self.headers.get('Content-Length','0'))
        if size>2_000_000:return self.send(413,'Too large')
        form=urllib.parse.parse_qs(self.rfile.read(size).decode())
        if form.get('token',[''])[0]!=TOKEN:return self.send(403,'Token rejected')
        try:
            incoming=json.loads(form['payload'][0]);records=incoming.get('profiles',[])
            data=json.loads((OUT/'prospects.json').read_text(encoding='utf-8'));by={p['handle']:p for p in data['profiles']}
            now=datetime.datetime.now(datetime.timezone.utc).isoformat()
            for p in records:
                h=p['handle'].strip().lower().lstrip('@');p.update(handle=h,id='ig:'+h,record_revision=now)
                old=by.get(h,{})
                by[h]={**old,**p}
            data['profiles']=sorted(by.values(),key=lambda p:(p['qualification']!='qualified',p['queue'],p['display_name'].casefold()))
            publish(data,(OUT/'gallery-template.html').read_text(encoding='utf-8'))
            log=OUT/'research-observations.jsonl'
            with log.open('a',encoding='utf-8') as f:f.write(json.dumps({'saved_at':now,**incoming},ensure_ascii=False)+'\n')
            self.send(200,'<h1>Research saved</h1><p>Updated '+str(len(records))+' profiles. Existing review choices retained.</p><p><a href="/">Continue research</a> · <a href="http://127.0.0.1:8766/Pustak-Instagram-Review.html">Open same gallery</a></p>')
        except Exception as e:self.send(400,'Save rejected: '+str(e))

if __name__=='__main__':
    print('Pustak intake listening only on http://127.0.0.1:8767',flush=True)
    ThreadingHTTPServer(('127.0.0.1',8767),Handler).serve_forever()
