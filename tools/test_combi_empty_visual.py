"""Capture initial claw independently of the later selection/gameplay fixture."""
import os,sys,json,struct,traceback
from pathlib import Path
import test_sound as em
from test_level_entry import enter_stage
from test_32x_sonic import address
from test_mm_32x import pixels,rgb
from mm_busy_fixture import seed_grounded_spawn
ROOT=Path(__file__).resolve().parents[1]
def main(label):
 em.test_rom=lambda:Path(os.environ['ENGINE_TEST_ROM']).read_bytes();c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.word(0xf700,1552);seed_grounded_spawn(c,1712,169);c.run(40)
 ptr=lambda a:c.word(a)<<16|c.word(a+2)
 root=next(a for a in range(0xd940,0xf500,74)if ptr(a)==address('World_Obj274')and c.byte(a+0x2c)==0x48)
 c.buttons={5};c.run(1);c.buttons.clear();c.run(23)
 assert c.word(root+0x30)==9
 x=c.word(root+16)-c.word(0xf700);y=c.word(root+20)-c.word(0xf704)
 p=struct.unpack('>256H',(ROOT/'32x/generated/ttz-palette.bin').read_bytes());pairs=(ROOT/'32x/generated/sprite-pair-tables.bin').read_bytes();blue={rgb(p[pairs[i*34]])for i in(2,3,4,5)}
 image=pixels(c);count=sum(image[yy][xx]in blue for yy in range(max(0,y+16),min(224,y+57))for xx in range(max(0,x-24),min(320,x+24)))
 c.save_frame(str(ROOT/f'TEMPfolder/combi-empty-{label}.png'))
 result=dict(label=label,state=9,blue_player_pixels_below_empty_claw=count)
 (ROOT/f'32x/generated/combi-empty-{label}.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)
 if label=='fixed':assert count==0,'Unexpected Sonic prize below empty claw'
if __name__=='__main__':
 try:main(sys.argv[1])
 except BaseException:traceback.print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)
 os._exit(0)
