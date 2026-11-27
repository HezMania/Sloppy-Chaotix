"""Fixed-window CPU/file ROM addressing guards; no emulation or timing."""
import hashlib,json,os
import test_32x_sonic as api
from pathlib import Path
from test_32x_sonic import physical_rom_offset,rom_bytes,patch_rom,pack_rom
R=Path(__file__).resolve().parents[1]
def main():
 image=bytearray((i*37+11)&255 for i in range(0x400000));cases=0
 for physical in(0,0x100,0x10000,0x3ffff,0x7fff0):
  for size in(0,1,2,16):
   mapped=physical+0x880000;assert physical_rom_offset(mapped,image=image,size=size)==physical;assert rom_bytes(image,mapped,size)==bytes(image[physical:physical+size]);cases+=1
 for value,size in((0x900000,0),(0x9fffff,0),(0xa00000,0),(0xff0000,0),(0xffffffff,0),(-1,0),(0x8fffff,2),(0x3fffff,2),(0x400000,0),(0x880000,-1)):
  try:physical_rom_offset(value,image=image,size=size)
  except AssertionError:cases+=1
  else:raise AssertionError(('Bad ROM span accepted',hex(value),size))
 for address in(0x1234,0x881234):
  oldlen=len(image);patch_rom(image,address,b'\x4e\x75');assert len(image)==oldlen and image[0x1234:0x1236]==b'\x4e\x75';pack_rom('>HI',image,address,0x4ef9,0x881000);assert image[0x1234:0x123a]==bytes.fromhex('4ef900881000');cases+=1
 for value in(0x900000,0xff0000):
  before=bytes(image)
  try:patch_rom(image,value,b'\x4e\x75')
  except AssertionError:pass
  else:raise AssertionError('Unsafe patch accepted')
  assert bytes(image)==before;cases+=1
 original_lookup=api.address
 try:
  api.address=lambda name:{'Mars_VBlank':0x881000,'RuntimeDiagnosticStart':0x8d7000,'RuntimeDiagnosticEnd':0x8d8000}[name]
  assert api.diagnostic_rom_address(size=512)==0x8d7000;cases+=1
  assert api.diagnostic_rom_address(offset=0xc00,size=256)==0x8d7c00;cases+=1
  for offset,size in((-1,1),(0,4097),(0xf00,257)):
   try:api.diagnostic_rom_address(offset=offset,size=size)
   except AssertionError:cases+=1
   else:raise AssertionError('Diagnostic range escaped ownership')
  os.environ['TEST_DIAGNOSTIC_CPU']='0x95000'
  try:api.diagnostic_rom_address(override_env='TEST_DIAGNOSTIC_CPU')
  except AssertionError:cases+=1
  else:raise AssertionError('Legacy physical executable accepted on RV0')
  del os.environ['TEST_DIAGNOSTIC_CPU']
  api.address=lambda name:{'Mars_VBlank':0x881000,'RuntimeDiagnosticStart':0x57000,'RuntimeDiagnosticEnd':0x58000}[name]
  assert api.diagnostic_rom_address(offset=0x400,size=1024)==0x8d7400;cases+=1
 finally:api.address=original_lookup
 report=dict(passed=True,cases=cases,address_lookup_remains_CPU_runtime=True,mirror_CPU_to_file_exact=True,bank900000_requires_explicit_ownership=True,RAM_rejected=True,span_bounds_checked=True,patch_cannot_grow_ROM=True,diagnostics_require_owned_fixed_CPU_span=True,NTSC_not_established=True)
 (R/'32x/generated/test-native-rom-offsets.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
if __name__=='__main__':main()
