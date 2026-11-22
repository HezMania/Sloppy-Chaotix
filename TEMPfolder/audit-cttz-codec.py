from pathlib import Path
import sys,json
sys.path.insert(0,'tools');from build_32x_cttz import encode_cttz,decode_cttz;from build_32x_ssz import encode_stream
r=Path.cwd();c=json.loads((r/'artunc/CTTZ Chaotix/Source.json').read_text());q=json.loads((r/'32x/generated/cttz-render-source.json').read_text());colors={int(k):v for k,v in q['source_color_map'].items()};seen=set();a=b=0;lzcases=0;decoded=0
for name,f in q['frames'].items():
 bank,frame=map(int,name.split(':'));v=c['source']['banks'][str(bank)][frame];pixels=bytes(colors[x]if x else 0 for x in bytes.fromhex(v['pixels']));key=v['width'],v['height'],pixels
 if key in seen:continue
 seen.add(key);e=encode_cttz(pixels);assert decode_cttz(e,len(pixels))==pixels;a+=(len(e)+3)&~3;b+=(len(encode_stream(pixels))+3)&~3;lzcases+=e[0]==3;decoded+=len(pixels)
print('unique',len(seen),'LZselected',lzcases,'decoded',decoded,'packed',a,'legacyRLE',b,'saving',b-a,'bridge',c['runtime']['bridge_bounds'])
