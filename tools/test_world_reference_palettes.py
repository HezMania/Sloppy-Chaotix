"""Independent original68000 oracle for ordinary World palette program clocks/colors."""
import ctypes as C,hashlib,json,os,struct,sys
from pathlib import Path
import test_sound as em
ROOT=Path(__file__).resolve().parents[1]
def advance(g,clock):
 pos,hold,d=clock;oldhold=hold;hold=(hold-1)&255
 if oldhold==0 or oldhold>=128:pos=0;d=4;hold=g['values'][0][1]
 elif hold==0:
  pos+=d//4
  if pos<0:d=4;pos+=2
  if pos==len(g['values']):
   if g['ending']==65535:pos=0
   else:d=-4;pos-=2
  hold=g['values'][pos][1]
 return[pos,hold,d]
def main():
 rom=(ROOT.parent/'chaotix-master/out/chaotix.32x').read_bytes();em.test_rom=lambda:rom;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(1);state=(ROOT/'exports/World Entrance/chaotix-original.state').read_bytes();source=json.loads((ROOT/'artunc/World Scenery/source.json').read_text());cases=0;groups_checked=0
 code=bytes.fromhex('46FC27002C7C00FFB1004EB9008B133213FC000100FFB0F060FE');c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 for time in range(4):
  for kind in range(3):
   groups=source['programs'][source['records'][time]['programs'][kind]]
   for hold in range(256):
    for position,direction in((0,4),(0,-4),(-1,4),(-1,-4)):
     assert c.dll.retro_unserialize(C.create_string_buffer(state),len(state))
     for i,b in enumerate(code):c.byte(0xb000+i,b)
     for i in range(64):c.byte(0xb100+i,0)
     c.byte(0xb108,255 if kind==0 else 0);c.word(0xb10a,0x4000);c.word(0xc1de,500);c.word(0xdff4,0);c.word(0xdff6,time*2);c.byte(0xc21d,128 if kind==2 else 0);c.byte(0xc25b,255 if kind==0 else 6)
     colors=[0x222]*64;clocks=[]
     for i,g in enumerate(groups):
      pos=0 if position==0 else len(g['values'])-1;clock=[pos,hold,direction]
      for j,v in enumerate(clock):c.byte(0xb110+i*3+j,v&255)
      clock=advance(g,clock);clocks.extend(v&255 for v in clock);colors[g['destination']//2]=g['values'][clock[0]][0]
     for i,v in enumerate([0x222]*64):c.word(0xd460+i*2,v)
     assert c.dll.retro_serialize(buf,size);b=bytearray(buf.raw);struct.pack_into('<I',b,81,0xffb000);struct.pack_into('<I',b,85,0x2700);assert c.dll.retro_unserialize(C.create_string_buffer(bytes(b)),size);c.run(1);assert c.byte(0xb0f0)==1
     assert[c.word(0xd460+i*2)for i in range(64)]==colors,('colors',time,kind,hold,position,direction)
     assert[c.byte(0xb110+i)for i in range(len(clocks))]==clocks,('clocks',time,kind,hold,position,direction,[c.byte(0xb110+i)for i in range(len(clocks))],clocks)
     groups_checked+=len(groups);cases+=1
 report=dict(source_rom_sha256=hashlib.sha256(rom).hexdigest(),original_68000_calls=cases,palette_groups=groups_checked,all_64_colors_checked=True,steady_state_programs_exact=True,kind_transition_exception='Intentional private-controller reset corrects originalA0 palette-memory corruption',status='PASS');(ROOT/'exports/World Entrance/original-native-palette-oracle.json').write_text(json.dumps(report,indent=2)+'\n');print(report);sys.stdout.flush();os._exit(0)
if __name__=='__main__':main()
