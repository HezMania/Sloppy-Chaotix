"""Bounded diagnostic: remove only World GPU work in a private ROM copy."""
import importlib,os,re,struct,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1];rom=bytearray((R/'TEMPfolder/world-release3.32x').read_bytes());native=(R/'TEMPfolder/world-release3.lst').read_text();sh=(R/'TEMPfolder/world-release3-sh2.lst').read_text();which=sys.argv[1]
def addr(name,listing):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',listing,re.M)[1],16)
if which=='component':at=0xa0000+addr('DrawObjectComponent',sh)-0x06000000
else:
 import json
 q=json.loads((R/'32x/generated/world-render-source.json').read_text());kernel=(R/'32x/generated/world-kernel.lst').read_text();name='WorldTransparentRestore'if which=='restore'else'WorldPaletteUpdate';at=addr('World_32XBank',native)+q['kernel_offset']+addr(name,kernel)
old=bytes(rom[at:at+4]);rom[at:at+4]=bytes.fromhex('000b0009');struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);path=R/f'TEMPfolder/world-profile-{which}.32x';path.write_bytes(rom);os.environ['WORLD_TEST_ROM']=str(path);os.environ['ENGINE_TEST_LISTING']=str(R/'TEMPfolder/world-release3.lst');os.environ['ENGINE_TEST_SH2_LISTING']=str(R/'TEMPfolder/world-release3-sh2.lst');print('PATCH',which,hex(at),old.hex(),flush=True)
import test_world_busy as t
t.scenario('auto',2,1,'cabinet');os._exit(0)
