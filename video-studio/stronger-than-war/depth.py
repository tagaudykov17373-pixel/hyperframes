import pathlib,urllib.request,numpy as np,cv2,onnxruntime as ort,hashlib,time
from urllib.parse import quote
p=pathlib.Path('media');p.mkdir(exist_ok=True)
# Source from Commons. Verified catalogue title; image must also be reviewed.
name='Docks at Sebastopol with ruins of Fort St. Paul.jpg'.replace(' ','_')
h=hashlib.md5(name.encode()).hexdigest()
url='https://upload.wikimedia.org/wikipedia/commons/'+h[0]+'/'+h[:2]+'/'+quote(name)
try:
 req=urllib.request.Request(url,headers={'User-Agent':'HistoricalArchiveFilm/1.0'})
 with urllib.request.urlopen(req,timeout=20) as f:b=f.read()
 (p/'docks.jpg').write_bytes(b);assert cv2.imread(str(p/'docks.jpg')) is not None
 print('DOCKS',len(b),flush=True)
except Exception as e: print('DOCKS unavailable',repr(e),flush=True)
urllib.request.urlretrieve('https://huggingface.co/onnx-community/depth-anything-v2-small/resolve/main/onnx/model.onnx','depth.onnx')
opt=ort.SessionOptions();opt.intra_op_num_threads=4;opt.inter_op_num_threads=1
s=ort.InferenceSession('depth.onnx',sess_options=opt,providers=['CPUExecutionProvider']);inp=s.get_inputs()[0]
for path in list(pathlib.Path('blender_art').glob('*.png'))+list(p.glob('*.jpg')):
 im=cv2.imread(str(path));h,w=im.shape[:2];im=cv2.cvtColor(im,cv2.COLOR_BGR2RGB);a=cv2.resize(im,(518,518),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255
 a=(a-np.array([.485,.456,.406],np.float32))/np.array([.229,.224,.225],np.float32);a=np.transpose(a,(2,0,1))[None]
 d=np.squeeze(s.run(None,{inp.name:a})[0]);lo,hi=np.percentile(d,[2,98]);d=np.clip((d-lo)/max(1e-8,hi-lo),0,1);d=cv2.resize(d,(w,h),interpolation=cv2.INTER_CUBIC)
 cv2.imwrite(str(p/(path.stem+'.depth.png')),(np.clip(d,0,1)*65535).astype('uint16'));print('DEPTH',path,flush=True)
