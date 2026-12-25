import urllib.request,urllib.parse,hashlib,pathlib,time
p=pathlib.Path('archive_sources');p.mkdir(exist_ok=True)
def grab(key,url):
    try:
        req=urllib.request.Request(url,headers={'User-Agent':'ArchiveFilmResearch/1.0'})
        with urllib.request.urlopen(req,timeout=18) as r:b=r.read()
        if b[:2]!=b'\xff\xd8':raise ValueError('not JPEG')
        (p/(key+'.jpg')).write_bytes(b);print(key,len(b),flush=True)
    except Exception as e: print(key,repr(e),flush=True)
for k,u in {
'city':'https://cdn.loc.gov/service/pnp/cph/3g00000/3g09000/3g09200/3g09214v.jpg',
'fenton':'https://cdn.loc.gov/service/pnp/cph/3g00000/3g09000/3g09100/3g09188v.jpg',
'road':'https://cdn.loc.gov/service/pnp/pga/05900/05909v.jpg',
'battery':'https://cdn.loc.gov/service/pnp/ppmsca/05600/05697v.jpg',
}.items():grab(k,u)
for k,n in [('bust','Даша Севастопольская.jpg'),('siege','Siege of Sevastopol 1855.jpg'),('evacuation','Embarkation of the sick at Balaklava.jpg')]:
    n=n.replace(' ','_');h=hashlib.md5(n.encode()).hexdigest();grab(k,'https://upload.wikimedia.org/wikipedia/commons/'+h[0]+'/'+h[:2]+'/'+urllib.parse.quote(n));time.sleep(3)
