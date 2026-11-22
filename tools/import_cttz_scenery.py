"""Explicit original attraction3/A8 scenery import; normal builds stay local."""
import json,re,struct,hashlib
from pathlib import Path
from audit_marina_madness import ROOT,REF,ROM,addr,ptr
from build_32x_sonic import nemesis
W=lambda p:struct.unpack_from('>H',ROM,p)[0]
SW=lambda p:struct.unpack_from('>h',ROM,p)[0]
L=lambda p:struct.unpack_from('>I',ROM,p)[0]
def entry(table,n,t):
 p=addr(table)+0xa8+n*8+t*2;return p+SW(p)
def relative(table,n,t):
 p=addr(table)+n*8+t*2;return p+SW(p)
def palettes(table,n,t):
 p=relative(table,n,t);result=[]
 for i in range(32):
  off=W(p+i*2)
  if not off:return result
  q=p+off;dest=W(q);q+=2;values=[]
  while W(q)<0xfffe:values.append([W(q),W(q+2)]);q+=4
  result.append(dict(destination=dest,values=values,ending=W(q)))
 raise ValueError(table)
def raster(n,t,maxy):
 table=addr('off_9BD340');p=table+SW(table+n*8+t*2);base=addr('off_9BD3D8');rows=[]
 for y in range((maxy+224+127)//128):
  group=W(p+y*2);q=base+SW(base+group);row=[]
  while W(q)<0x8000:
   count,mode,source=struct.unpack_from('>HHI',ROM,q);q+=8
   if mode==0:row.extend([255]*count)
   else:
    step={4:8,8:1,20:16}[mode];source=ptr(source)
    for i in range(count):
     target=L(source+i//step*4);assert 0xffffc25e<=target<=0xffffc31e and (target-0xffffc25e)%4==0
     row.append((target-0xffffc25e)//4)
  assert len(row)==128;rows.extend(row)
 return rows

def main():
 folder=ROOT/'artunc/CTTZ Scenery';folder.mkdir(exist_ok=True);atlas=None;source=dict(attraction=3,stage_table_offset=0xa8,stages=[],programs={},animations=[])
 text=(REF/'src/main.asm').read_text();dispatch=text.split('off_8B1054:',1)[1].split('; -------------------------------------------------------------------------',1)[0];assert re.findall(r'dc.w\s+(\w+)-\*',dispatch)[3]=='loc_8B12EE';assert 'lea\toff_9B9C14,a2' in text.split('loc_8B12EE:',1)[1].split('loc_8B1302:',1)[0]
 first={}
 for n in range(1,6):
  for t in range(4):
   p=entry('off_9B52B4',n,t);data=bytearray()
   while L(p)!=0xffffffff:data.extend(nemesis(ROM[ptr(L(p)): ]));p+=4
   if atlas is None:atlas=bytes(data)
   assert bytes(data)==atlas and len(atlas)==2048
   p=entry('StageAnimArt',n,t);assert W(p)==2 and W(p+10)==0xffff;frames=ptr(L(p+2));script=ptr(L(p+6));poses=[]
   while ROM[script]<128:
    duration,frame=ROM[script:script+2];script+=2;q=frames+SW(frames+frame*2);src,dest,words=struct.unpack_from('>IHH',ROM,q);offset=src-0xffffe200;assert offset>=0 and offset+words*2<=len(atlas)
    poses.append(dict(duration=duration,frame=frame,source_offset=offset,destination=dest//32,bytes=words*2))
   assert len(poses)==4 and ROM[script]==128
   if not source['animations']:source['animations']=poses
   assert source['animations']==poses
   for tile in range(16):first[759+tile]=atlas[tile*32:(tile+1)*32].hex()
   fg=ptr(L(entry('StageBoundsIndex',n,t)));bg=ptr(L(entry('StageBoundsIndex',n,t)+4));f=list(struct.unpack_from('>HHBB4H',ROM,fg));b=list(struct.unpack_from('>HHBB4H',ROM,bg));keys=[]
   for table in ('off_9B9C14','off_9B9B94','off_9B9BD4'):
    key=f'{relative(table,n,t)+0x700000:08X}';source['programs'][key]=palettes(table,n,t);keys.append(key)
   source['stages'].append(dict(level=n,time=t,foreground=f,background=b,palette=list(struct.unpack_from('>64H',ROM,entry('StagePalettes',n,t))),programs=keys,raster=raster(n,t,b[6])))
 source['atlas_bytes']=2048;source['source_dispatch']=dict(normal='Obj3_0004 subtype6 / loc_8B12EE / off_9B9C14',direction='subtype16 / loc_8B1512 / off_9B9B94|9BD4',animation='type2 / sub_8B1D9E; StageFlagsCbit3 deletes until stage entry')
 (folder/'source.json').write_text(json.dumps(source,separators=(',',':'))+'\n');(folder/'Animation Pixels.bin').write_bytes(atlas);(folder/'mutable-first-tiles.json').write_text(json.dumps(dict(attraction=3,source_tiles=first),indent=2)+'\n');print('CTTZ scenery:20variants,2048residentbytes,49accumulators,4poses,',len(source['programs']),'paletteprograms')
if __name__=='__main__':main()
