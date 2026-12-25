import urllib.request, urllib.parse, hashlib, concurrent.futures, pathlib
names={
'siege':'Siege of Sevastopol 1855.jpg',
'harbor':'Crimean War; a blazing battle in and around the harbour at S Wellcome V0015789.jpg',
'hospital':'Crimean War, Russia; appalling conditions as seen in the int Wellcome V0015411.jpg',
'doctor':'Hospital in Sebastopol. Dr. Durgan attending the wounded. Wellcome M0003650.jpg',
'evacuation':'Embarkation of the sick at Balaklava.jpg',
'fenton':'Fenton-Balaklava-harbor.jpeg',
'city':'Sebastopol with the Redan, Malakoff & Mamelon LCCN2001699637.jpg',
'bust':'Даша Севастопольская.jpg',
'ambulance':'Crimean War, Russia; the siege of Sebastopol, collecting the Wellcome V0015374.jpg',
}
pathlib.Path('assets').mkdir(exist_ok=True)
def get(item):
    key,name=item
    name=name.replace(' ','_')
    h=hashlib.md5(name.encode()).hexdigest()
    url='https://upload.wikimedia.org/wikipedia/commons/'+h[0]+'/'+h[:2]+'/'+urllib.parse.quote(name)
    req=urllib.request.Request(url,headers={'User-Agent':'HistoricalArchiveFilm/1.0 (educational archival video; GitHub Actions)'})
    try:
        with urllib.request.urlopen(req,timeout=25) as r: b=r.read()
        if len(b)<5000: raise ValueError('short file')
        pathlib.Path('assets/'+key+'.jpg').write_bytes(b);print(key,len(b),flush=True)
    except Exception as e: print(key,repr(e),flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex: list(ex.map(get,names.items()))
