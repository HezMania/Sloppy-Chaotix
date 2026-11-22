"""Execute real SH2 writes to both framebuffer windows in an isolated snapshot."""
import ctypes as C,hashlib,json,os,struct,subprocess,sys
from pathlib import Path
import test_sound as em
from test_stage_mask_sh2 import chunks
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'

def main():
 rom=Path(os.environ['ENGINE_TEST_ROM']);em.test_rom=rom.read_bytes
 cases=[('word',0x1234,0,0x1234),('word',0x1234,0x56,0x1256),('word',0x1234,0x7800,0x7834),('long',0x11223344,0x00120034,0x11123334),('long',0x11223344,0,0x11223344)]
 asm=[' org $0603F000',' mov.l #$24000200,r1',' mov.l #$24020200,r2',' mov.l #$0603F100,r4']
 for kind,before,write,_ in cases:
  suffix='w'if kind=='word'else'l'
  asm.extend([f' mov.l #${before:X},r0',f' mov.{suffix} r0,@r1',f' mov.l #${write:X},r0',f' mov.{suffix} r0,@r2',f' mov.{suffix} @r1,r0'])
  if kind=='word':asm.append(' extu.w r0,r0')
  asm.extend([' mov.l r0,@r4',' add #4,r4'])
 asm.extend(['done: bra done',' nop',' lits'])
 stem=ROOT/'TEMPfolder/framebuffer-overwrite-fixture';stem.with_suffix('.asm').write_text('\n'.join(asm)+'\n')
 result=subprocess.run([str(ROOT/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(stem.with_suffix('.asm').relative_to(ROOT))+','+str(stem.with_suffix('.bin').relative_to(ROOT))],capture_output=True)
 assert not result.returncode,result.stdout+result.stderr
 payload=stem.with_suffix('.bin').read_bytes();assert len(payload)<256
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(720);c.word(0xa3f0,0x60fe)
 size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size);c.dll.retro_serialize(buf,size);state=bytearray(buf.raw);parts=chunks(state)
 struct.pack_into('<I',state,81,0xffffa3f0);struct.pack_into('<I',state,85,0x2700)
 pos,_=parts[36];raw=state[pos:pos+262144];ram=bytearray(262144);ram[::2]=raw[1::2];ram[1::2]=raw[::2]
 ram[0x3f000:0x3f000+len(payload)]=payload;ram[0x3fc00:0x3fc04]=bytes.fromhex('affe0009')
 raw[::2]=ram[1::2];raw[1::2]=ram[::2];state[pos:pos+262144]=raw
 for kind,pc in((26,0x0603f000),(29,0x0603fc00)):
  pos,_=parts[kind];struct.pack_into('<I',state,pos+64,pc)
 assert c.dll.retro_unserialize(C.create_string_buffer(bytes(state)),size)
 c.run(8);c.dll.retro_serialize(buf,size);after=buf.raw;pos,_=chunks(after)[36];raw=after[pos:pos+262144]
 ram[::2]=raw[1::2];ram[1::2]=raw[::2];values=struct.unpack_from('>5I',ram,0x3f100)
 for case,actual in zip(cases,values):assert actual==case[3],(case,hex(actual))
 proof=dict(passed=True,rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),cases=[dict(kind=k,before=a,write=b,after=v)for(k,a,b,_),v in zip(cases,values)],scope='Actual isolated SH2 framebuffer write semantics; no gameplay or timing conclusion.')
 (OUT/'test-framebuffer-overwrite.json').write_text(json.dumps(proof,indent=2)+'\n');print(json.dumps(proof))

if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except:__import__('traceback').print_exc();sys.stderr.flush();os._exit(1)
