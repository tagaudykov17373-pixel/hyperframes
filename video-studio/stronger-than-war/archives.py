import os, urllib.request, pathlib, numpy as np, cv2, onnxruntime as ort
p=pathlib.Path('media');p.mkdir(exist_ok=True)
sources={
 'archive_city':'https://cdn.loc.gov/service/pnp/ppmsca/05600/05685v.jpg',
 'archive_camp':'https://cdn.loc.gov/service/pnp/cph/3g00000/3g09000/3g09300/3g09322v.jpg',
 'archive_rescue':'https://cdn.loc.gov/service/pnp/ppmsca/05600/05699v.jpg'
}
for k,u in sources.items():
 try:
    req=urllib.request.Request(u,headers={'User-Agent':'HistoricalFilmResearch/1.0'})
    with urllib.request.urlopen(req,timeout=40) as f:b=f.read()
    (p/(k+'.jpg')).write_bytes(b);assert cv2.imread(str(p/(k+'.jpg'))) is not None
    print(k,len(b),flush=True)
 except Exception as e: print(k,repr(e),flush=True)
url='https://huggingface.co/onnx-community/depth-anything-v2-small/resolve/main/onnx/model.onnx'
urllib.request.urlretrieve(url,'depth.onnx')
opt=ort.SessionOptions();opt.intra_op_num_threads=4;opt.inter_op_num_threads=1
s=ort.InferenceSession('depth.onnx',sess_options=opt,providers=['CPUExecutionProvider'])
inp=s.get_inputs()[0];print(inp.name,inp.shape,flush=True)
for path in p.glob('*.jpg'):
 im=cv2.imread(str(path));h,w=im.shape[:2];im=cv2.cvtColor(im,cv2.COLOR_BGR2RGB);a=cv2.resize(im,(518,518),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255
 a=(a-np.array([.485,.456,.406],np.float32))/np.array([.229,.224,.225],np.float32);a=np.transpose(a,(2,0,1))[None]
 d=np.squeeze(s.run(None,{inp.name:a})[0]);lo,hi=np.percentile(d,[2,98]);d=np.clip((d-lo)/max(1e-8,hi-lo),0,1)
 d=cv2.resize(d,(w,h),interpolation=cv2.INTER_CUBIC);cv2.imwrite(str(path.with_suffix('.depth.png')),(np.clip(d,0,1)*65535).astype('uint16'));print('DEPTH',path,flush=True)
