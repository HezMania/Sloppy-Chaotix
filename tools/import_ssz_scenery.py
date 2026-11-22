"""One-time extraction of original SSZ raster, animation and palette programs."""
import json,re,struct
from pathlib import Path
from audit_speed_slider import ROOT,REF,ROM,addr,entry,ptr
from build_32x_sonic import nemesis

def w(p):return struct.unpack_from('>H',ROM,p)[0]
def sw(p):return struct.unpack_from('>h',ROM,p)[0]
def l(p):return struct.unpack_from('>I',ROM,p)[0]
def relative(table,n,t):
 p=addr(table)+n*8+t*2;return p+sw(p)
def accumulator_map():
 text=(REF/'src/main.asm').read_text();part=text.split('sub_88844E:',1)[1].split('loc_888566:',1)[0]
 values={'d0':1};coefficient={}
 for op,args in re.findall(r'^\s*(move\.l|add\.l)\s+([^\n;]+)',part,re.M):
  a,b=(v.strip() for v in args.split(','))
  if a not in values:continue
  if b.startswith(('word_FFC','dword_FFC')):coefficient[int(b.rsplit('_',1)[1],16)]=values[a]
  elif b.startswith('d'):
   if op=='move.l':values[b]=values[a]
   else:values[b]=values.get(b,0)+values[a]
 rates={}
 part=text.split('loc_888566:',1)[1].split('btst',1)[0]
 for op,value,target in re.findall(r'^\s*(subi|addi)\.l\s+#\$([0-9A-F]+),(\w+)',part,re.M):rates[int(target.rsplit('_',1)[1],16)]=int(value,16)*(-1 if op=='subi' else 1)
 return [(coefficient.get(p,0),rates.get(p,0)) for p in range(0xFFC25E,0xFFC31E,4)]
def raster(n,t,state,maxy):
 table=addr('off_9BC95A' if state else 'off_9BC8F2');groups=table+sw(table+n*8+t*2)
 rows=[];waves=[]
 for row in range((maxy+224+127)//128):
  group=w(groups+row*2);assert group<128,(n,t,state,group,row)
  base=addr('off_9BC9F8');p=base+sw(base+group);pixels=[]
  while w(p)<0x8000:
   count,mode,source=struct.unpack_from('>HHI',ROM,p);p+=8
   assert mode in (0,4,8,20),(n,t,state,mode)
   if mode==0:pixels.extend([255]*count)
   else:
    source=ptr(source);step={4:8,8:1,20:16}[mode]
    for i in range(count):
     a=l(source+(i//step)*4);index=(a-0xFFFFC25E)//4
     assert (a-0xFFFFC25E)%4==0 and 0<=index<48,(hex(a),n,t,state)
     pixels.append(index)
  assert len(pixels)==128,(n,t,state,row,len(pixels))
  base=addr('off_9BD29E');p=base+sw(base+group);pos=row*128
  while w(p)<0x8000:
   count,mode,source=struct.unpack_from('>HHI',ROM,p);p+=8
   assert mode in (24,28),(n,t,state,mode)
   if mode==28:
    source=ptr(source);phase,config=l(source),l(source+4);assert phase in (0xFFFFC31E,0xFFFFC326)
    amplitude,delta,rate={0xFFFFC322:(3,8,8),0xFFFFC32A:(2,16,8)}[config]
    waves.append([pos,pos+count,(phase-0xFFFFC31E)//8,amplitude,delta,rate])
   pos+=count
  rows.extend(pixels)
 return dict(rows=rows,waves=waves)
def palette_program(p):
 destination=w(p);p+=2;assert destination<128 and not destination&1
 pairs=[]
 while w(p)<0xfffe:
  color,duration=w(p),w(p+2);p+=4;assert 0<duration<256
  pairs.append([color,duration])
 if w(p)==0xfffe:pairs+=pairs[-2:0:-1]
 return dict(destination=destination,frames=[color for color,duration in pairs for _ in range(duration)])
def palette_set(p):
 result=[]
 for i in range(40):
  offset=w(p+i*2)
  if not offset:return result
  result.append(palette_program(p+offset))
 raise ValueError('Unterminated palette set')
def main():
 folder=ROOT/'artunc/SSZ Scenery';folder.mkdir(exist_ok=True)
 coefficients=accumulator_map();assert len(coefficients)==48
 result=dict(accumulators=coefficients,stages=[],palette_programs={},palette_regions={})
 primary_palette={}
 for n in range(1,6):
  for t in range(4):
   p=relative('off_9BE56E',n,t);split,base=w(p),w(p+2)
   a=relative('off_9BE5AE',n,t);first=[sw(a),sw(a+2)]
   a=relative('off_9BE5EE',n,t);second=[sw(a),sw(a+2)]
   fg=ptr(l(entry('StageBoundsIndex',n,t)));bg=ptr(l(entry('StageBoundsIndex',n,t)+4));origin=w(fg);maximum=w(bg+10)
   stage=dict(level=n,time=t,origin=origin,split=split,base=base,first=first,second=second,maxy=maximum)
   a=relative('off_9BE63E',n,t);stage['threshold']=w(a)
   a=addr('off_9BE402');a=a+n*2+sw(a+n*2);stage['palette_area']=[w(a),w(a)+0x210]
   stage['rasters']=[raster(n,t,state,maximum) for state in (0,1)]
   stage['palette_primary']=[];stage['palette_regions']=[]
   for table in ('off_9B70C2','off_9B7248'):
    p=relative(table,n,t);key=f'{p:X}';result['palette_programs'].setdefault(key,palette_set(p));stage['palette_primary'].append(key)
   a=relative('off_9B55E8',n,t)
   for state in (0,1):
    thresholds,ids=ptr(l(a+state*8)),ptr(l(a+state*8+4));regions=[]
    for i in range(24):
     threshold=sw(thresholds+i*2);identity=w(ids+i*2);regions.append([threshold,identity])
     if str(identity) not in result['palette_regions']:
      pal=addr('unk_9B573A')+(identity<<4);program=l(addr('off_9BE356')+identity)
      if program!=0xffffffff:
       q=ptr(program)+n*8+t*2;program=q+sw(q)+0x700000
      result['palette_regions'][str(identity)]=dict(colors=[w(pal+i*2) for i in range(32)],program=None if program==0xffffffff else f'{ptr(program):X}')
      if program!=0xffffffff:result['palette_programs'].setdefault(f'{ptr(program):X}',palette_set(ptr(program)))
     if threshold<0:break
    stage['palette_regions'].append(regions)
   result['stages'].append(stage)
 # Native S1 uses a different sine scale; keep the original 14-bit samples.
 listing=(REF/'out/chaotix.lst').read_text(errors='replace');m=re.search(r'^([0-9A-F]{8}) +word_8F575C:',listing,re.M);p=int(m[1],16)-0x880000
 (folder/'Sine.bin').write_bytes(ROM[p:p+512])
 ram=bytearray();p=entry('off_9B52B4',1,0)
 while l(p)!=0xffffffff:ram.extend(nemesis(ROM[ptr(l(p)): ]));p+=4
 result['animations']=[]
 for index in range(3):
  record=entry('StageAnimArt',1,0)+index*10;table=ptr(l(record+2));frames=[]
  for pose in (0,1):
   q=table+sw(table+pose*2);source,destination,length=struct.unpack_from('>IHH',ROM,q)
   assert source>=0xffffe200 and not destination&1
   data=bytes(ram[source-0xffffe200:source-0xffffe200+length*2]);assert len(data)==length*2
   frames.append(data.hex())
  result['animations'].append(dict(destination=destination//32,duration=10,frames=frames))
 for label,dest,duration,size in (('unk_9BE182',0x3b00,1,128),('unk_9BE202',0x6da0,2,256)):
  p=addr(label);source=ROM[p:p+size];frames=[]
  for pose in range(16):
   phase=(-pose*4)&0x3c;data=bytearray(size)
   for batch in range(size//128):
    for segment,d in enumerate((0,64,32,96)):
     begin=batch*128+(64 if segment>=2 else 0)
     for y in range(8):data[batch*128+d+y*4:batch*128+d+y*4+4]=source[begin+phase:begin+phase+4];phase=(phase-4)&0x3c
   frames.append(data.hex())
  result['animations'].append(dict(destination=dest//32,duration=duration,frames=frames))
 (folder/'source.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
 print('SSZ source scenery: 20 stage/time records, 48 scroll accumulators, 5 original tile animations,',len(result['palette_programs']),'palette programs')
if __name__=='__main__':main()
