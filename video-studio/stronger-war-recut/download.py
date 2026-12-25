import urllib.request,hashlib, pathlib,subprocess
from urllib.parse import quote
p=pathlib.Path('source');p.mkdir(exist_ok=True)
name='Defence_of_Sevastopol.webm';h=hashlib.md5(name.encode()).hexdigest()
url='https://upload.wikimedia.org/wikipedia/commons/'+h[0]+'/'+h[:2]+'/'+quote(name)
req=urllib.request.Request(url,headers={'User-Agent':'HistoricalFilmResearch/1.0'})
with urllib.request.urlopen(req,timeout=90) as r,open(p/'sevastopol.webm','wb') as f:
 while True:
  b=r.read(1024*1024)
  if not b:break
  f.write(b)
print('Downloaded', (p/'sevastopol.webm').stat().st_size,flush=True)
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(p/'sevastopol.webm'),'-an','-vf','fps=1/10,scale=160:-2,tile=8x7:padding=2:margin=2','-q:v','3',str(p/'sheet_%02d.jpg')],check=True)
