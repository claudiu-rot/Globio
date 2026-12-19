import numpy as np, os, sys, json
from PIL import Image
E0=np.load('/tmp/build/eq.npy')
_H,_W=E0.shape; _lat=90-(np.arange(_H)+.5)*180/_H
_k=np.where(_lat>=-85.05)[0].max(); E0[_k+1:]=2500
_lon=-180+(np.arange(_W)+.5)*360/_W
import json
from PIL import ImageDraw
_m=Image.new('L',(_W,_H),0); _d=ImageDraw.Draw(_m)
for poly in json.load(open('/tmp/wa/ice.json'))[0]['coordinates']:
  for ring in poly[:1]:
    _d.polygon([((x+180)/360*_W,(90-y)/180*_H) for x,y in ring],fill=255)
ICE0=(_lat[:,None]<-60)|(np.asarray(_m)>0)
OUT='/tmp/build/out'; os.makedirs(OUT+'/t',exist_ok=True)
stops=np.array([[-1e4,172,196,138],[0,172,196,138],[150,196,210,152],[400,222,216,166],[800,216,194,146],
 [1500,194,166,124],[2500,170,142,112],[3500,180,164,150],[4600,236,232,228],[6500,252,252,252]],np.float32)
def color(E):
  return np.stack([np.interp(E,stops[:,0],stops[:,c]) for c in (1,2,3)],-1)
def render(E,exag,ice):
  H,W=E.shape; lat=np.radians(90-(np.arange(H)+.5)*180/H)
  cell=2*np.pi*6371000/W
  dx=cell*np.maximum(np.cos(lat),0.08)[:,None]
  El=np.maximum(E,0)*exag
  gx=(np.roll(El,-1,1)-np.roll(El,1,1))/(2*dx)
  up=np.vstack([El[:1],El[:-1]]); dn=np.vstack([El[1:],El[-1:]])
  gy=(up-dn)/(2*cell)   # north minus south
  # normal = (-gx,-gy,1); light from NW, alt 40
  def sh(az,alt):
    az,alt=np.radians(az),np.radians(alt)
    lx,ly,lz=np.cos(alt)*np.sin(az),np.cos(alt)*np.cos(az),np.sin(alt)
    n=np.sqrt(gx*gx+gy*gy+1); return (-gx*lx-gy*ly+lz)/n/lz
  s=0.65*sh(315,40)+0.35*sh(270,55)
  m=np.clip(1+(s-1)*0.75,0.35,1.25)
  C=color(E); C[ice]=(238,242,245); C=C*m[...,None]
  # ocean pixels: flat lowland colour (vector coastline clips the land)
  C[(E<=0)&~ice]=stops[1,1:]; C[(E<=0)&ice]=(238,242,245)
  return np.clip(C,0,255).astype(np.uint8)
def down(E,k):
  H,W=E.shape; return E.reshape(H//k,k,W//k,k).mean((1,3))
# base 2048x1024
b=render(down(E0,4),14,down(ICE0.astype(np.float32),4)>.5)
Image.fromarray(b).save(OUT+'/base.webp',quality=82,method=6)
Image.fromarray(b).save(OUT+'/base.jpg',quality=85)
# detail 8192x4096 -> 8x4 tiles of 1024
d=render(E0,7,ICE0)
Image.fromarray(d[::4,::4]).save('/tmp/build/preview_detail.png')
land=[]
for ty in range(4):
  for tx in range(8):
    e=E0[ty*1024:(ty+1)*1024,tx*1024:(tx+1)*1024]
    if (e>0).mean()<0.0005: continue
    Image.fromarray(d[ty*1024:(ty+1)*1024,tx*1024:(tx+1)*1024]).save(f'{OUT}/t/{tx}_{ty}.webp',quality=80,method=6)
    land.append(f'{tx}_{ty}')
print(land)
