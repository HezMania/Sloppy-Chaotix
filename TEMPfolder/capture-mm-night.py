import sys;sys.path.insert(0,'tools')
"""Capture decoded Marina Madness object banks from the local reference ROM (read-only).
Run this, then export_chaotix_objects.py with the resulting snapshot and reference folder.
The stored sprites.json means ordinary engine builds do not need this step.
"""
import ctypes as C
from pathlib import Path
import re,struct,sys
import test_sound as emulator
ROOT=Path(r'F:\SonLVL\Dissasemblies\Sonic Engine')
reference=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT.parent/'chaotix-master'
rom=(reference/'out/chaotix.32x').read_bytes()
listing=(reference/'out/chaotix.lst').read_text(errors='replace')
loop=int(re.search(r'^([0-9A-F]{8})[^\n]*\bGameLoop:',listing,re.M)[1],16)
emulator.test_rom=lambda:rom
core=emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll')
core.run(1000)
for address,value in [(0xdff2,4),(0xdff4,1),(0xdff6,6),(0xe038,8),(0xe03a,0x1c),(0xdfde,0x18)]:
    core.word(address,value)
core.dll.retro_serialize_size.restype=C.c_size_t
size=core.dll.retro_serialize_size();buffer=C.create_string_buffer(size)
assert core.dll.retro_serialize(buffer,size)
state=bytearray(buffer.raw)
# PicoDrive CPU chunk: PC and SR. Resume outside the boot interrupt handler.
struct.pack_into('<I',state,81,loop);struct.pack_into('<I',state,85,0x2300)
assert core.dll.retro_unserialize(C.create_string_buffer(bytes(state)),size)
core.run(960)
assert core.dll.retro_serialize(buffer,size)
target=ROOT/'exports/Marina Madness/chaotix-original-night.state'
target.write_bytes(buffer.raw)
print('Captured reference sprite banks:',target)

import os,sys
sys.stdout.flush();os._exit(0)
