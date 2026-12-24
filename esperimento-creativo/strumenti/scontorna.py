import cv2,numpy as np,onnxruntime as ort,sys
s=ort.InferenceSession("/home/claude/lab/modelli/isnet.onnx",providers=["CPUExecutionProvider"]); inp=s.get_inputs()[0]
def maschera(im):
    x=cv2.resize(im,(1024,1024),interpolation=cv2.INTER_LINEAR)[...,::-1].astype(np.float32); x=x/max(x.max(),1e-6); x=(x-.5)/1.0; y=s.run(None,{inp.name:x.transpose(2,0,1)[None].astype(np.float32)})[0][0,0]; y=(y-y.min())/(y.max()-y.min()); return cv2.resize(y,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC)
for a,b in zip(sys.argv[1::2],sys.argv[2::2]):
    im=cv2.imread(a); h,w=im.shape[:2]; m=np.clip(maschera(im),0,1); cv2.imwrite(b,np.dstack([im,(m*255).astype(np.uint8)])); v=(im*m[...,None]+np.array([80,200,255])*(1-m[...,None])).astype(np.uint8); cv2.imwrite(b.replace(".png","-v.jpg"),cv2.resize(v,(600,int(600*h/w)))); print(a,im.shape,m.mean())
