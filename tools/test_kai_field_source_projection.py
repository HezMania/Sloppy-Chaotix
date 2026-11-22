"""Compare source-derived ModeB quads against original field-on/off capture."""
import json,struct,sys
from pathlib import Path
import math
from build_title_art import png_pixels
from kai_field_geometry import project
R=Path(__file__).resolve().parents[1]
s=(R/'TEMPfolder/reference-kai-entry.state').read_bytes();p=12;chunks={}
while p+5<len(s):
 k,n=struct.unpack_from('<BI',s,p);p+=5
 if not n:break
 chunks[k]=s[p:p+n];p+=n
pal=[((v&31)*255//31,(v>>5&31)*255//31,(v>>10&31)*255//31)for(v,)in struct.iter_unpack('<H',chunks[38])]
_,_,on=png_pixels(R/'TEMPfolder/kai-field-on.png');_,_,off=png_pixels(R/'TEMPfolder/kai-field-off.png')
pred=[[-1]*320 for _ in range(224)]
polys=project(0,-152,200,256)
for q in polys:
 v=q['vertices']
 for y in range(max(0,min(p[1]for p in v)),min(224,max(p[1]for p in v))):
  xs=[]
  for i,(x1,y1)in enumerate(v):
   x2,y2=v[(i+1)%4]
   if min(y1,y2)<=y<max(y1,y2):xs.append(x1+(y-y1)*(x2-x1)/(y2-y1))
  if len(xs)>=2:
   for x in range(max(0,math.ceil(min(xs))),min(320,math.ceil(max(xs)))):pred[y][x]=q['color']
changed=covered=matched=0;fail=[]
for y in range(224):
 for x in range(320):
  a=on[y][x];b=off[y][x]
  if a==b or(x<90 and y<55):continue
  changed+=1;c=pred[y][x]
  if c<0:continue
  covered+=1;want=pal[c]
  if max(abs(a[i]-want[i])for i in range(3))<=3:matched+=1
  elif len(fail)<12:fail.append(dict(x=x,y=y,original=a,projected_color=c,expected=want))
r=dict(original_changed_pixels_excluding_HUD=changed,covered_by_original_projected_quads=covered,matching_original_RGB555=matched,visible_quads=len(polys),first_color_differences=fail,coverage_fraction=covered/changed,color_match_fraction=matched/changed)
(R/'32x/generated/kai-field-reference-geometry.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
