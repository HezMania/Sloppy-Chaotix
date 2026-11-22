"""Boot, play and reset the secondary native build without patching its image."""
import hashlib,json,os,sys,traceback
from pathlib import Path
import test_sound as em
ROOT=Path(__file__).resolve().parents[1]
def main():
 path=Path(os.environ['NATIVE_TEST_ROM']);image=path.read_bytes();em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(720)
 assert c.byte(0xf600)==4 and c.word(0xff84)==0
 assert bytes(c.byte(0xffc8+i)for i in range(5))==bytes([1]*5)
 c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 assert c.byte(0xf600)==12 and c.word(0xfe10)==0x800 and c.byte(0xd005)==2
 assert not (c.word(0xd4a0)|c.word(0xd4a2))
 __import__('test_level_entry').enter_stage(c,0)
 c.word(0xfe30,0);c.word(0xfe10,0x100);c.word(0xfe02,1);c.run(480)
 assert c.byte(0xf600)==12 and c.word(0xfe10)==0x100
 x=c.word(0xd010);c.buttons.add(7);c.run(90);c.buttons.clear()
 assert c.word(0xd010)>x and c.byte(0xd005)<6
 c.dll.retro_reset();c.run(720)
 assert c.byte(0xf600)==4 and c.word(0xff84)==0
 assert bytes(c.byte(0xffc8+i)for i in range(5))==bytes([1]*5)
 report=dict(status='PASS',rom_sha256=hashlib.sha256(image).hexdigest(),title_boot=True,default_sonic_alone=True,solo_start_has_no_partner=True,legacy_and_ghz_playable=True,reset_defaults=True)
 (ROOT/'32x/generated/test-world-native-build.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
