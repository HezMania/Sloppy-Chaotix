"""Exercise the MM empty-SAT cache on actual VDP memory across entry/hide/reappear."""
import ctypes as C,hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import test_sound as em
from test_32x_sonic import address
ROOT=Path(__file__).resolve().parents[1]
def scenario():
 path=Path(os.environ['MM_TEST_ROM']);raw=path.read_bytes();image=bytearray(raw);sprite=address('v_spritetablebuffer');count=address('v_spritecount');upload=address('Mars_UploadSprites')
 asm=f''' org $7FE00
 tst.b ($FFFFF5C0).w
 beq.s done
 clr.b ($FFFFF5C0).w
 lea ($FF7420).l,a0
 lea (${sprite:X}).w,a1
 move.w #159,d0
copy:
 move.l (a0)+,(a1)+
 dbf d0,copy
 move.b ($FF7400).l,(${count:X}).w
 tst.b ($FFFFF5C5).w
 beq.s capture
 move.w #$100,($A11100).l
waitBus:
 btst #0,($A11100).l
 bne.s waitBus
capture:
 move.w ($A11100).l,($FF7404).l
 jsr (${upload:X}).l
 move.w ($A11100).l,($FF7406).l
 tst.b ($FFFFF5C5).w
 beq.s busDone
 move.w #0,($A11100).l
busDone:
 move.b #1,($FF7402).l
done:rts
'''
 name=f'TEMPfolder/mm-sat-oracle-{os.getpid()}';(ROOT/(name+'.asm')).write_text(asm);p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',name+'.asm,'+name+'.bin'],cwd=ROOT,capture_output=True);assert not p.returncode,p.stdout
 payload=(ROOT/(name+'.bin')).read_bytes();assert len(payload)<=256;image[0x7fe00:0x7fe00+len(payload)]=payload;struct.pack_into('>I',image,address('VBla_Music')+2,0x7fe00);struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 em.test_rom=lambda:bytes(image);c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xfe10,0x500);c.word(0xfe02,1);c.run(480)
 for slot in range(128):
  at=0xd000+slot*74;v=address('TTZ_Return') if slot<32 else 0;c.word(at,v>>16);c.word(at+2,v)
 c.byte(0xf744,1);c.byte(0x9f29,1);c.word(0xf63a,1);c.run(3)
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buffer=C.create_string_buffer(size)
 def video():
  assert c.dll.retro_serialize(buffer,size);p=12
  while p+5<size:
   k,n=struct.unpack_from('<BI',buffer.raw,p);p+=5
   if k==3:
    chunk=buffer.raw[p:p+n];return bytes(v for i in range(0,len(chunk),2)for v in(chunk[i+1],chunk[i]))
   p+=n
  assert False
 current=bytearray(c.byte((sprite&65535)+i) for i in range(640));checked=0
 for phase,n in enumerate((0,0,0,1,0,0,2,0,0,80,0,0,5,5,0,0,1,0)):
  if n:
   for i in range(640):current[i]=(phase*37+i*13)&255
  else:current[:4]=b'\0'*4
  # Every nonempty SAT needs a terminating empty entry unless already at80.
  if n<80:current[n*8:n*8+4]=b'\0'*4
  for i,b in enumerate(current):c.byte(0x7420+i,b)
  c.byte(0xf5c5,phase&1);c.byte(0x7400,n);c.byte(0x7402,0);c.byte(0xf5c0,1);c.run(1);assert c.byte(0x7402)==1
  # Only BUSACK bit0 of the high byte is defined; the other bits are open bus.
  assert (c.word(0x7404)^c.word(0x7406))&0x100==0,('Z80 bus ownership changed',phase,c.word(0x7404),c.word(0x7406))
  actual=video()[0xf800:0xfa80];length=min(n+1,80)*8;assert actual[:length]==current[:length],('SATpayload',phase,n,actual[:length].hex(),current[:length].hex())
  assert c.byte(0xffbd)==(not n),('SATcacheflag',phase,n,c.byte(0xffbd));checked+=1
 # Loading/title modes must invalidate and perform the original upload, even0.
 c.byte(0xf600,0x8c);c.byte(0xffbd,1)
 for i in range(8):current[i]=0 if i<4 else 0xa0+i
 for i,b in enumerate(current):c.byte(0x7420+i,b)
 c.byte(0x7400,0);c.byte(0xf5c0,1);c.run(1);assert c.byte(0xffbd)==0 and video()[0xf800:0xf808]==current[:8],'Title/loading invalidation'
 c.byte(0xf600,12);c.byte(0xf5c0,1);c.run(1);assert c.byte(0xffbd)==1 and video()[0xf800:0xf808]==current[:8],'First gameplay empty clear'
 return dict(rom_sha256=hashlib.sha256(raw).hexdigest(),actual_sat_transitions=checked,native_hide_reappear=True,first_empty_clear_preserved=True,title_loading_invalidates=True,all_active_sat_payload_bytes_exact=True,no_z80_bus_ownership_changes=True)
if __name__=='__main__':
 try:
  report=scenario();(ROOT/'32x/generated/test-mm-empty-sat.json').write_text(json.dumps(report,indent=2)+'\n');print(report,flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
