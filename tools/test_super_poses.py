"""All original Super poses, both facings, through the actual 32X renderer."""
import os,sys,struct,json,traceback
import test_super_sonic as t
from import_players import frame,table,word
from export_sonic_sprites import render

def main(choice=1):
 c=t.boot(0,choice,0x200,2);t.transform(c,999);active=c.byte(0xf7f4)-1
 for a in range(0xd940,0xf500,74):t.put(c,a,0)
 t.put(c,0xd000,t.address('DisplaySprite'));t.put(c,0xd4a0,0);t.put(c,0xd4ea,0);c.byte(0xf744,1);c.word(0xd010,c.word(0xf700)+160);c.word(0xd014,c.word(0xf704)+90);c.byte(0xd02a,0);c.byte(0xd026,0);c.byte(0xd02d,0);c.word(0xd00a,0x8000);c.run(4)
 source=t.ROOT.parent/'Sonic 2';maps=(source/'mappings/sprite/Sonic.bin').read_bytes();d=(source/'mappings/spriteDPLC/Sonic.bin').read_bytes();n=word(d,0)//2;scripts=[]
 for i in range(n):
  at=word(d,i*2);k=word(d,at);scripts.append(bytes([k])+d[at+2:at+2+k*2])
 maps=table([frame(maps,i)for i in range(n)]);scripts=table(scripts);art=(source/"art/uncompressed/Sonic's art.bin").read_bytes();cases=[]
 for original,dense in t.report['frame_ids'].items():
  if not int(original):continue
  raw,_,_=render(maps,scripts,art,int(original),cell=128)
  for facing in(0,1):
   for _ in range(4):c.byte(0xd022,dense);c.byte(0xd004,4|facing);c.byte(0xd02a,facing);c.word(0xfe04,100);c.run(1)
   m=t.memory(c);pal=struct.unpack_from('>256H',m,t.labels['BGPalette']);pair=t.labels['SpritePairTables']+active*512;mapping=[m[pair+i*34]for i in range(16)];actual=t.pixels(c);bad=[];checked=0
   for sy in range(128):
    for sx in range(128):
     value=raw[sy*128+sx]
     if not value:continue
     x=160+(63-sx if facing else sx-64);y=90+sy-64
     want=t.rgb(pal[mapping[value]]);checked+=1
     if actual[y][x]!=want:bad.append((x,y,actual[y][x],want))
   assert not bad,('Original pose pixels',original,dense,facing,len(bad),bad[:3])
   cases.append(dict(original=int(original),dense=dense,facing=facing,pixels=checked))
 result=dict(rom_sha256=t.hashlib.sha256(t.ROM.read_bytes()).hexdigest(),passed=True,cases=cases,checked_pixels=sum(x['pixels']for x in cases));(t.OUT/f'super-all-poses-{choice}.json').write_text(json.dumps(result,indent=2));print('PASS',len(cases),'poses/facings;',result['checked_pixels'],'original pixels',flush=True)
if __name__=='__main__':
 try:main(int(sys.argv[1])if len(sys.argv)>1 else 1)
 except BaseException:traceback.print_exc();sys.stdout.flush();os._exit(1)
 sys.stdout.flush();os._exit(0)
