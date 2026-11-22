"""Supplied sign sheets; lossless resident streams, no generated artwork."""
from build_32x_ssz import encode_stream,decode_stream
from build_32x_cttz import lz4_encode,lz4_decode

def encode_common(raw):
 raw=bytes(raw);choices=[encode_stream(raw),bytes([5])+lz4_encode(raw)]
 colors=sorted(set(raw)|{0})
 if len(colors)<=16 and not len(raw)%2:
  lut={v:i for i,v in enumerate(colors)}
  pairs=bytes((lut[a]<<4)|lut[b] for a,b in zip(raw[::2],raw[1::2]))
  choices.append(bytes([6])+bytes(colors+[0]*(16-len(colors)))+lz4_encode(pairs))
 return min(choices,key=len)

def decode_common(data,size):
 if data[0]==5:return lz4_decode(data[1:],size)
 if data[0]==6:
  pairs=lz4_decode(data[17:],size//2);pal=data[1:17]
  return bytes(pal[v] for pair in pairs for v in (pair>>4,pair&15))
 return decode_stream(data,size)

def build_signpost(root,out,sheets,index,rle_primitive,primitives,models,colors,free_slots):
 def crop(name,x,y,w,h):return [[index(p)for p in row[x:x+w]]for row in sheets[name][2][y:y+h]]
 pole=rle_primitive(crop('Signpost Spin',12,32,24,24))
 egg=rle_primitive(crop('Signpost Spin',0,0,48,32))
 side=rle_primitive(crop('Signpost Spin',56,0,32,32))
 edge=rle_primitive(crop('Signpost Spin',116,0,8,32))
 models[22]=[(-24,-24,egg,0),(-12,8,pole,0)]
 models[23]=[(-16,-24,side,0),(-12,8,pole,0)]
 models[24]=[(-4,-24,edge,0),(-12,8,pole,0)]
 models[25]=[(-16,-24,side,1),(-12,8,pole,0)]
 names=['Sonic','Knuckles','Tails','Mighty','Vector','Espio','Charmy']
 rgba={name:[p for row in sheets['Signpost Characters'][2][:32]for p in row[x:x+48]]for name,x in zip(names,range(0,384,56))}
 def rgb(p):
  r,g,b,a=p
  return 0 if not a else 0x8000|((r*31+127)//255)|((g*31+127)//255)<<5|((b*31+127)//255)<<10
 streams={name:encode_common(bytes(index(p)for p in rgba[name])) for name in ('Sonic','Tails')}
 missing={name:sorted({rgb(p)for p in rgba[name]}-{0}-set(colors)) for name in names}
 pool=[next(free_slots)for _ in range(max(map(len,missing.values())))]
 banks={}
 for name in names:
  local=dict(colors);overrides={}
  for value,slot in zip(missing[name],pool):local[value]=slot;overrides[slot]=value
  if name not in streams:streams[name]=encode_common(bytes(local.get(rgb(p),0)for p in rgba[name]))
  banks[name]=overrides
 import json
 (out/'signpost-palettes.json').write_text(json.dumps(dict(pool=pool,banks=banks),indent=2)+'\n')
 stride=(max(map(len,streams.values()))+3)&~3
 for name,data in streams.items():(out/('signpost-'+name.lower()+'.bin')).write_bytes(data+bytes(((len(data)+3)&~3 if name=='Tails' else stride)-len(data)))
 (out/'signpost-default.bin').write_bytes((out/'signpost-sonic.bin').read_bytes()+(out/'signpost-tails.bin').read_bytes())
 (out/'signpost-layout.asm').write_text(f'SignpostPortraitStride: equ {stride}\n')
 overrides={}
 for slot in range(2):
  n=len(primitives);primitives.append((0,48,32));overrides[n]=f'SignpostPortraits+{slot*stride}+2'
  models[26+slot]=[(-24,-24,n,0),(-12,8,pole,0)]
 return overrides,{slot:0x8000 for slot in pool},dict(stride=stride,streams={k:len(v)for k,v in streams.items()},models=list(range(22,28)),anchor=[-24,-24],height=56,source_names=names)
