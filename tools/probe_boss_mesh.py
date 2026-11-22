import ctypes as C,re,struct,subprocess,sys,os
from pathlib import Path
import test_sound as em
R=Path(__file__).resolve().parents[1];F=R.parent/'chaotix-master';O=R/'exports/Chaotix Bosses'
l=(F/'out/chaotix.lst').read_text(errors='replace')
a=int(re.search(r'^([0-9A-F]{8})[^\n]*\bQueueMarsDrawCmds:',l,re.M)[1],16)
stem=O/'mesh-probe';stem.with_suffix('.asm').write_text(f" org $FFFFA300\n jsr (${a:X}).l\n move.w #2,($A15120).l\nMeshWait: tst.w ($A15120).l\n bne.s MeshWait\n move.w #$B055,($FFFFA3F0).w\nMeshDone: bra.s MeshDone\n")
p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
assert p.returncode==0,p.stdout
em.test_rom=lambda:(F/'out/chaotix.32x').read_bytes();c=em.Core(R/'tools/32x/picodrive_libretro.dll');c.run(1)
s=(R/'32x/generated/chaotix-original.state').read_bytes();c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();c.dll.retro_unserialize(C.create_string_buffer(s),n)
for i,v in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa300+i,v)
packet=struct.pack('>11H',0x0b00,(int(sys.argv[1])<<8)|3,17,34,51,68,85,102,119,136,153)
base=0xd45e-len(packet);c.word(0xd01e,base)
for i,v in enumerate(packet):c.byte(base+i,v)
c.word(0xa3f0,0)
b=C.create_string_buffer(n);c.dll.retro_serialize(b,n);s=bytearray(b.raw);struct.pack_into('<I',s,81,0xffffa300);struct.pack_into('<I',s,85,0x2300);c.dll.retro_unserialize(C.create_string_buffer(bytes(s)),n);c.run(30);c.dll.retro_serialize(b,n)
(O/f'mesh-{sys.argv[1]}.state').write_bytes(b.raw)
print(hex(c.word(0xa3f0)));sys.stdout.flush();os._exit(0)

