"""Controlled real IRQ interruption of an owned MD command copy; no speed claim."""
import ctypes as C
import hashlib,json,os,struct,subprocess,traceback,sys
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
ROOT=Path(__file__).resolve().parents[1]

def main():
 image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720)
 c.dll.retro_serialize_size.restype=C.c_size_t
 size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 c.dll.retro_unserialize.argtypes=[C.c_void_p,C.c_size_t];c.dll.retro_unserialize.restype=C.c_bool
 def save():
  assert c.dll.retro_serialize(buf,size);return bytes(buf.raw)
 def restore(b):assert c.dll.retro_unserialize(C.create_string_buffer(b),size)
 def mem(a,n):return bytes(c.byte(a+i)for i in range(n))
 initial=save();rows=[]
 for scene,enable,debug,pause in ((12,1,0,0),(12,0,0,0),(12,1,1,0),(12,1,0,1),(4,0,1,1)):
  for split in (0,2,16,254):
   restore(initial)
   payload=bytes((i*73+19)&255 for i in range(256))
   for i,b in enumerate(payload):c.byte(0x1000+i,b)
   c.word(0xf5aa,0x4250);c.word(0x7b82,2);c.byte(0xf600,scene);c.byte(0xff8d,5)
   c.byte(0x7d79,enable);c.byte(address('v_debuguse'),debug);c.word(address('f_pause'),pause)
   c.byte(0x7d7e,1);c.word(0x7d1e,0)
   for i in range(0x1200):c.byte(0x3c00+i,0xa5)
   c.word(0x3bfe,0x6996);c.word(0x4e00,0x9669)
   source=f''' org $FF7E00
 move.w #$2700,sr
 lea ($FF3C00).l,a0
 jsr (${address('BP_MD_Begin'):X}).l
 st ($FF7D78).l
 lea ($FF1000).l,a0
 move.w #{split},d1
 move.l #$40000000,d2
 moveq #2,d3
 jsr (${address('CBMD_Capture'):X}).l
 lea ($FF7D00).l,a0
 lea ($FF7E80).l,a1
 moveq #7,d0
CopyGlobals: move.l (a0)+,(a1)+
 dbf d0,CopyGlobals
 pea Returned(pc)
 move.w #$2700,-(sp)
 jmp (${address('VBlank'):X}).l
Returned:
 lea ($FF7D00).l,a0
 lea ($FF7EA0).l,a1
 moveq #7,d0
AfterGlobals: move.l (a0)+,(a1)+
 dbf d0,AfterGlobals
 lea ($FF1000+{split}).l,a0
 move.w #{256-split},d1
 move.l #$40000000,d2
 moveq #2,d3
 jsr (${address('CBMD_Capture'):X}).l
 jsr (${address('BP_MD_End'):X}).l
 move.w #1,($FF7EFC).l
Stopped: bra.s Stopped
'''
   # Main-boss chunk audit leaves2000..23FF free; observations use7E80..BF.
   source=source.replace('org $FF7E00','org $FF2000')
   stem=ROOT/f'TEMPfolder/main-md-irq-{os.getpid()}'
   stem.with_suffix('.asm').write_text(source)
   p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
   assert not p.returncode,p.stdout+p.stderr
   code=stem.with_suffix('.bin').read_bytes();assert len(code)<0x400
   for i,b in enumerate(code):c.byte(0x2000+i,b)
   c.word(0x7efc,0);raw=bytearray(save());at=12
   while at+5<len(raw):
    kind,n=struct.unpack_from('<BI',raw,at);at+=5
    if kind==1:
     struct.pack_into('<I',raw,at+64,0xff2000);struct.pack_into('<I',raw,at+68,0x2700);break
    at+=n
   else:raise AssertionError('Native CPU missing')
   restore(bytes(raw))
   for _ in range(8):
    c.run(1)
    if c.word(0x7efc):break
   assert c.word(0x7efc)==1,('IRQ did not return',scene,split)
   assert mem(0x7e80,32)==mem(0x7ea0,32),('IRQ changed active capture globals',scene,enable,debug,pause,split)
   assert c.word(0x7d18)==0
   expected=struct.pack('>HHI',split,2,0x40000000)+payload[:split]+struct.pack('>HHI',256-split,2,0x40000000)+payload[split:]
   assert mem(0x4000,len(expected))==expected,('Owned stream mismatch',scene,split)
   assert c.word(0x3c0c)==0x400+len(expected)
   assert mem(0x3c40,0x3c0)==b'\xa5'*0x3c0
   assert c.word(0x3bfe)==0x6996 and c.word(0x4e00)==0x9669
   rows.append(dict(scene=scene,enable=enable,debug=debug,pause=pause,split=split,globals_and_stream_exact=True))
 report=dict(rom_sha256=hashlib.sha256(image).hexdigest(),cases=rows,real_vblank_irq=True,performance_verified=False)
 (ROOT/'32x/generated/test-boss-main-capture-interrupt.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)

if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
