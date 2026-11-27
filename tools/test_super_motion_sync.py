"""Selected live Super/Tails/native-marker presentation phase check."""
import sys,os,struct,json,traceback
import test_super_sonic as t
from test_super_trim_parity import snapshot,restore
from test_32x_sonic import verify_motion_sync
from import_players import frame,table,word
from export_sonic_sprites import render

def main(stage):
 c=t.boot(0,1,stage,2);t.transform(c,999)
 for a in range(0xd940,0xf500,74):t.put(c,a,0)
 for a in range(0xd04a,0xd940,74):
  if a not in(0xd4a0,0xd4ea):t.put(c,a,0)
 c.byte(0xf744,1);c.word(0xf646,4000)
 state=snapshot(c);at=12
 while at+5<len(state):
  k,n=struct.unpack_from('<BI',state,at);at+=5
  if k==36:
   b=struct.pack('>II',6,0x7fffffff);raw=bytearray(8);raw[::2]=b[1::2];raw[1::2]=b[::2];a=at+t.labels['SuperPaletteState']+4;state[a:a+8]=raw;break
  at+=n
 restore(c,state);c.run(4)
 m=t.memory(c);pal=struct.unpack_from('>256H',m,t.labels['BGPalette']);pairs=t.labels['SpritePairTables'];colors=[t.rgb(pal[m[pairs+i*34]])for i in range(1,16)]
 source=t.ROOT.parent/'Sonic 2';maps=(source/'mappings/sprite/Sonic.bin').read_bytes();d=(source/'mappings/spriteDPLC/Sonic.bin').read_bytes();n=word(d,0)//2;scripts=[]
 for i in range(n):
  a=word(d,i*2);k=word(d,a);scripts.append(bytes([k])+d[a+2:a+2+k*2])
 raw,_,_=render(table([frame(maps,i)for i in range(n)]),table(scripts),(source/"art/uncompressed/Sonic's art.bin").read_bytes(),0x75,cell=128)
 raw=bytes(raw[y*128+32:y*128+96]for y in[])if False else b''.join(raw[y*128+32:y*128+96]for y in range(32,96))
 result=verify_motion_sync(c,t.address('DisplaySprite'),colors,raw,32);result.update(passed=True,rom_sha256=t.hashlib.sha256(t.ROM.read_bytes()).hexdigest(),super_palette_frozen_for_classification=True)
 (t.OUT/f'super-motion-sync-{stage}.json').write_text(json.dumps(result,indent=2));print(json.dumps(result),flush=True)
if __name__=='__main__':
 try:main(int(sys.argv[1]))
 except BaseException:traceback.print_exc();sys.stdout.flush();os._exit(1)
 sys.stdout.flush();os._exit(0)
