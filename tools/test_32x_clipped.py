"""Exact resident bitmap colors at all screen edges and four parent flips."""
import json,os,struct,sys,traceback,hashlib
from pathlib import Path
import test_aa_32x as t
from build_32x_ssz import decode_stream
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'

def scenario(region='auto'):
 c=t.core(region);checked=cases=0;empty=0;model_count=0
 sites=((-8,112),(7,112),(313,112),(328,112),(160,-8),(160,7),(160,217),(160,232),(7,7),(313,217))
 for zone,prefix in((4,'aa'),(3,'ssz'),(5,'mm')):
  c.word({4:0xff98,3:0xff90,5:0xff8e}[zone],2);c.word(0xfe10,zone*256);c.word(0xfe02,1);c.run(480);c.byte(0xf744,1)
  t.long(c,0xd04a,0);t.long(c,0xd000,t.address('TTZ_Return'));c.word(0xd010,c.word(0xf700)-256);c.run(4)
  for a in range(0xd940,0xf500,74):t.blank(c,a)
  obj=0xd940;t.long(c,obj,t.address('DisplaySprite'));t.long(c,obj+12,t.address('Map_'+prefix.upper()+'Objects'))
  c.byte(obj+7,127);c.word(obj+8,0x180);c.word(obj+0x3e,256)
  report=json.loads((OUT/f'{prefix}-render-source.json').read_text());bank=(OUT/f'{prefix}-object-bank.bin').read_bytes();palette=struct.unpack_from('>96H',bank,report['palette_base']+192)
  sources={p:decode_stream(bank[report['pixel_base']+offset:],w*sh) for p,(offset,w,sh,h,scale) in enumerate(report['primitives'])}
  model_count+=len(report['models'])
  for frame,model in enumerate(report['models']):
   c.byte(obj+0x22,frame)
   for flip in range(4):
    c.byte(obj+4,0x44|flip);c.byte(obj+0x2a,flip)
    for cx,cy in sites:
     c.word(obj+16,(c.word(0xf700)+cx)&65535);c.word(obj+20,(c.word(0xf704)+cy)&65535);c.run(4);actual=t.pixels(c);expected={}
     for dx,dy,p,flags in model[4]:
      offset,w,sh,h,scale=report['primitives'][p];data=sources[p]
      if flip&1:dx=-dx-w
      if flip&2:dy=-dy-h
      flags^=flip
      for y in range(h):
       sy=(h-1-y if flags&2 else y)*scale//256
       if sy>=sh or not 0<=cy+dy+y<224:continue
       for x in range(w):
        xx=cx+dx+x;v=data[sy*w+(w-1-x if flags&1 else x)]
        if v and 0<=xx<320:expected[xx,cy+dy+y]=t.rgb(palette[v])
     for (x,y),color in expected.items():assert actual[y][x]==color,('Clipped source pixel',region,prefix,frame,flip,cx,cy,x,y,hex(actual[y][x]),hex(color))
     checked+=len(expected);cases+=1;empty+=not expected
  assert c.byte(0xf600)==12 and c.byte(0xd005)==2
 result=dict(region=region,rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),models=model_count,cases=cases,checked_pixels=checked,empty_cases=empty,edges=10,flips=4)
 (OUT/f'test-resident-clipped-{region}.json').write_text(json.dumps(result,indent=2)+'\n');return result
if __name__=='__main__':
 try:print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto')),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
