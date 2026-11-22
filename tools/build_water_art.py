"""Import the supplied Chaotix water sheets losslessly into the resident MM bank."""
import json,struct
from pathlib import Path
from build_title_art import png_pixels
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'
NAMES=('Splash','Surface','Bubbles','Countdown')
def rgb555(pixel):
 r,g,b,a=pixel
 return 0 if not a or (r,g,b)==(0,0,0) else 0x8000|((b*31+127)//255)<<10|((g*31+127)//255)<<5|((r*31+127)//255)
def sheets():return {n:png_pixels(ROOT/f'artunc/Water32X/{n}.png',alpha=True) for n in NAMES}
def assign_colors(cram,occupied):
 colors={rgb555(p) for w,h,im in sheets().values() for row in im for p in row}-{0}
 missing=sorted(colors-set(cram));free=iter(n for n in range(181,224) if n not in occupied)
 for color in missing:cram[next(free)]=color
 return cram
def append_models(contract):
 sheets_=sheets();palette=struct.unpack('>256H',(OUT/'ttz-palette.bin').read_bytes())
 by_color={color:i for i,color in enumerate(palette) if i>=96 and color&0x8000}
 frames=[];models=contract['models'];names=contract['names'];report=[];used=set()
 def frame(sheet,x,y,w,h,ox=None,oy=None):
  sw,sh,im=sheets_[sheet];assert x+w<=sw and y+h<=sh,(sheet,x,y,w,h,sw,sh)
  points={(xx,yy):by_color[rgb555(im[y+yy][x+xx])] for yy in range(h) for xx in range(w) if rgb555(im[y+yy][x+xx])}
  assert points,(sheet,x,y,w,h)
  left=min(xx for xx,yy in points);right=max(xx for xx,yy in points)+1
  top=min(yy for xx,yy in points);bottom=max(yy for xx,yy in points)+1
  # The indexed cache requires even source widths.
  if (right-left)&1:right+=1
  raw=bytes(points.get((xx,yy),0)for yy in range(top,bottom)for xx in range(left,right))
  used.update(raw);i=len(frames)
  frames.append(dict(x=left+(ox if ox is not None else -w//2),y=top+(oy if oy is not None else -h//2),width=right-left,height=bottom-top,pixels=raw.hex()))
  return i
 def add(name,f,parts=None):
  names[name]=len(models);models.append((parts if parts is not None else [(2000,f,0,0,0)],256));return names[name]
 splash=[]
 for i,(x,w) in enumerate(((0,16),(16,32),(48,48),(96,32),(128,48),(176,40),(216,40))):
  splash.append(add(f'MM_WaterSplash_{i}',frame('Splash',x,0,w,32,oy=-31)))
 surface=[]
 for i,x in enumerate((0,40,80)):
  im=sheets_['Surface'][2]
  bottom=max(y for y in range(16) for xx in range(x,x+32)if rgb555(im[y][xx]))
  f=frame('Surface',x,0,32,16,oy=-bottom)
  surface.append(add(f'MM_WaterSurface_{i}',f,[(2000,f,-144+32*n,0,0)for n in range(10)]))
 spawners=[]
 for i,(x,y,w,h) in enumerate(((0,0,16,24),(32,0,16,24),(0,24,16,32))):
  spawners.append(add(f'MM_WaterSpawner_{i}',frame('Bubbles',x,y,w,h,oy=-h)))
 bubbles=[]
 for i,(x,w) in enumerate(((0,8),(16,8),(32,8),(48,16),(72,16))):
  bubbles.append(add(f'MM_WaterBubble_{i}',frame('Countdown',x,0,w,16)))
 air=add('MM_WaterAirBubble',frame('Bubbles',64,24,32,32))
 outlines=[];numbers=[]
 for i in range(6):
  outlines.append(add(f'MM_WaterOutline_{i}',frame('Countdown',i*24,24,16,32)))
 for i in range(6):
  numbers.append(add(f'MM_WaterNumber_{i}',frame('Countdown',i*24,56,16,24)))
 contract['source']['banks']['2000']=frames
 contract['public_count']=len(models)
 report=dict(splash=splash,surface=surface,spawners=spawners,bubbles=bubbles,air=air,outlines=outlines,numbers=numbers,source_indices=sorted(used-{0}),frames=frames)
 (OUT/'water-art-source.json').write_text(json.dumps(report,indent=2)+'\n')
 return report
