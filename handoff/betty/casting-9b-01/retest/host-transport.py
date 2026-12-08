import json,threading,tempfile
from pathlib import Path
from http.server import ThreadingHTTPServer
from urllib.request import Request,urlopen
from urllib.error import HTTPError
from tools.ledger_ui import App,handler

def call(server,path,data):
 request=Request('http://127.0.0.1:'+str(server.server_port)+path,data=json.dumps(data).encode(),headers={'Content-Type':'application/json'})
 try: response=urlopen(request,timeout=20)
 except HTTPError as e:response=e
 with response:return response.status,json.load(response)
with tempfile.TemporaryDirectory() as tmp:
 a,b=[App(topic_base=Path(tmp)/side/'topics') for side in ('source','destination')]
 servers=[ThreadingHTTPServer(('127.0.0.1',0),handler(app)) for app in (a,b)]
 for s in servers:threading.Thread(target=s.serve_forever,daemon=True).start()
 try:
  status,c=call(servers[0],'/api/collections/create',{'name':'Host portable'});assert status==200
  status,result=call(servers[0],'/api/source/import',{'corpus':c['corpus'],'title':'Host field','url':'https://example.org/host','text':'Color: violet'});assert status==200
  status,backup=call(servers[0],'/api/collections/export',{'corpus':c['corpus']});assert status==200
  status,restored=call(servers[1],'/api/collections/restore',{'backup':backup});assert status==200 and restored['corpus']==c['corpus']
  status,again=call(servers[1],'/api/collections/export',{'corpus':c['corpus']});assert status==200 and backup==again
  status,refused=call(servers[1],'/api/collections/restore',{'backup':backup});assert status==400 and 'collision' in refused['error']
  status,answer=call(servers[1],'/api/query',{'corpus':c['corpus'],'question':'What is the color for record '+result['id']+'?'});assert status==200 and answer['reader']['kind']=='return'
  print(json.dumps({'passed':True,'routes':['create','import','export','restore','query'],'exact_backup_equal':True,'collision':refused,'answer':answer},ensure_ascii=False,indent=2))
 finally:
  for s in servers:s.shutdown();s.server_close()
