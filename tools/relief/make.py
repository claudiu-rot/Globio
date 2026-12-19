import numpy as np, os, json
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
T='/tmp/terr/5'; N=32; S=256
M=np.zeros((N*S,N*S),np.float32)
for x in range(N):
  for y in range(N):
    a=np.asarray(Image.open(f'{T}/{x}_{y}.png').convert('RGB')).astype(np.float32)
    M[y*S:(y+1)*S,x*S:(x+1)*S]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
np.save('/tmp/build/merc.npy',M)
# reproject to equirect 8192x4096
W,H=8192,4096
lat=90-(np.arange(H)+.5)*180/H
latc=np.clip(lat,-85.05,85.05)
ym=(1-np.log(np.tan(np.pi/4+np.radians(latc)/2))/np.pi)/2*(N*S)-.5
y0=np.clip(np.floor(ym).astype(int),0,N*S-2); fy=(ym-y0)[:,None]
E=np.empty((H,W),np.float32)
xs=(np.arange(W)+.5)*(N*S)/W-.5; x0=np.floor(xs).astype(int)%(N*S); x1=(x0+1)%(N*S); fx=(xs-np.floor(xs))[None,:]
for r0 in range(0,H,512):
  sl=slice(r0,r0+512)
  a=M[y0[sl]]; b=M[y0[sl]+1]
  top=a[:,x0]*(1-fx)+a[:,x1]*fx; bot=b[:,x0]*(1-fx)+b[:,x1]*fx
  E[sl]=top*(1-fy[sl])+bot*fy[sl]
E[lat>85.05]=-3000
np.save('/tmp/build/eq.npy',E)
print(E.min(),E.max())
