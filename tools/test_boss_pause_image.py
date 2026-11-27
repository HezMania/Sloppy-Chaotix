"""Actual pause ownership/hardware oracle; correctness only, never speed evidence."""
import ctypes as C,hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_level_entry import request_stage
from test_boss_md_capture import chunks
from test_32x_sonic import address
ROOT=Path(__file__).resolve().parents[1]
def main(enc):
 base_image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();image=bytearray(base_image)
 # Instrument only the pause drain call, retaining its actual SceneBarrier.
 # The copied slot is an independent oracle artifact, never a production owner.
 listing=Path(os.environ['ENGINE_TEST_LISTING']).read_text()
 import re
 block=listing[listing.index('BPN_PauseBarrier:'):]
 hit=re.search(r'(?m)^([0-9A-F]{8}) 6100 [0-9A-F]{4}\s+bsr.w BPN_SceneBarrier',block)
 assert hit
 if os.environ.get('BOSS_PAUSE_NEGATIVE')=='1':image[address('BPN_FinishNativeReady'):address('BPN_FinishNativeReady')+2]=bytes.fromhex('4e75')
 site=int(hit.group(1),16);image[site:site+4]=bytes.fromhex('4eb8f5c0');struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);image=bytes(image)
 # One-shot actual source-boundary pause: after EndNative and before its
 # first MD capture. Defer that call once and latch Start for the NORMAL
 # MainLoop PauseGame caller, guaranteeing pending ownership on fast scenes.
 begin=address('BPN_EndUpdate');end=address('BPN_SceneBarrier')
 needle=struct.pack('>HI',0x4eb9,address('CBMD_MainCapture'))
 sites=[a for a in range(begin,end,2)if image[a:a+6]==needle];assert len(sites)==1
 inject=ROOT/f'TEMPfolder/pause-source-inject-{enc}'
 inject.with_suffix('.asm').write_text(f''' org $95400
 move.w sr,-(sp)
 movem.l d0-a6,-(sp)
 tst.w ($FF7ED0).l
 beq.s Done
 clr.w ($FF7ED0).l
 movea.l ($FF7B8E).l,a0
 move.w 4(a0),($FF7ED2).l
 move.w 2(a0),($FF7ED4).l
 move.w (a0),($FF7ED6).l
 ori.b #$80,($FF7BD6).l
 movem.l (sp)+,d0-a6
 move.w (sp)+,sr
 rts ; one deferred capture; normal MainLoop PauseGame now owns the request
Done:
 movem.l (sp)+,d0-a6
 move.w (sp)+,sr
 jmp (${address("CBMD_MainCapture"):X}).l
''')
 result=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(inject.with_suffix('.asm'))+','+str(inject.with_suffix('.bin'))],capture_output=True);assert not result.returncode,result.stdout+result.stderr
 code=inject.with_suffix('.bin').read_bytes();assert image[0x95400:0x95400+len(code)]==b'\xff'*len(code)
 image=bytearray(image);image[0x95400:0x95400+len(code)]=code;image[sites[0]:sites[0]+6]=struct.pack('>HI',0x4eb9,0x95400)
 struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);image=bytes(image)
 em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
 c.run(720);c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 c.word(0xf5ac,2);request_stage(c,{1:0x504,2:0x204,3:0x304,4:0x404,5:0x604,6:0x800,7:0x800}[enc],encounter=enc)
 def long(a):return c.word(a)<<16|c.word(a+2)
 def step():c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
 for _ in range(2400):
  step()
  if c.word(0x7b82)==2 and long(0x7bb4)>30:break
 else:raise AssertionError('Cold pipeline did not present')
 if os.environ.get('BOSS_MAIN_CAPTURE')=='1':
  c.byte(0x7d79,1)
  for _ in range(90):step()
 c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();buf=C.create_string_buffer(n)
 c.dll.retro_unserialize.argtypes=[C.c_void_p,C.c_size_t];c.dll.retro_unserialize.restype=C.c_bool
 def save():assert c.dll.retro_serialize(buf,n);return bytes(buf.raw)
 def observe():
  q=chunks(save());fs=struct.unpack_from('<H',q[32],0x4a)[0]&1
  return dict(vram=q[3],cram=q[5],vsram=q[6],display_registers=q[8][:19],gpu=q[37][fs*131072:(fs+1)*131072],clut=q[38])
 stemcopy=ROOT/f'TEMPfolder/pause-copy-{enc}'
 stemcopy.with_suffix('.asm').write_text(f''' org $FFF5C0
 movem.l d0-d1/a0-a1,-(sp)
 lea ($FF3C00).l,a0
 move.w ($FF7BA4).l,d0
 cmp.w 4(a0),d0
 beq.s Found
 lea ($FF4E00).l,a0
Found:
 move.l a0,($FF7EC0).l
 lea ($FF7E80).l,a1
 moveq #15,d1
Copy: move.l (a0)+,(a1)+
 dbf d1,Copy
 movem.l (sp)+,d0-d1/a0-a1
 jmp (${address("BPN_SceneBarrier"):X}).l
''')
 proc=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stemcopy.with_suffix('.asm'))+','+str(stemcopy.with_suffix('.bin'))],capture_output=True);assert proc.returncode==0,proc.stdout+proc.stderr
 for i,b in enumerate(stemcopy.with_suffix('.bin').read_bytes()):c.byte(0xf5c0+i,b)
 rows=[]
 for cycle in range(3):
  epoch=c.word(0x7b84)
  c.word(0x7ed6,0);c.word(0x7ed0,1)
  for _ in range(600):
   step()
   if c.word(0xf63a)==1 and c.word(0x7b82)==0:break
  else:raise AssertionError('Pause did not drain')
  assert c.word(0x7ed6)&0x98==8,('Injected source had no pending NativeReady producer',c.word(0x7ed6))
  expected=c.word(0x7ed2);assert c.word(0x7ed4)==epoch
  assert long(0x7b92)==0 and c.word(0xf5aa)==0
  ticket=c.word(0x7ba4)
  assert ((ticket-expected)&65535)<32768,('Newest native image was cancelled',expected,ticket)
  source=long(0x7ec0)&65535
  assert source in(0x3c00,0x4e00) and c.word(0x7e84)==ticket and c.word(0x7e80)==0x80,('Presented header not retained',ticket,source,c.word(0x7e80),c.word(0x7e84))
  owned=bytes(c.byte(0x7e80+i)for i in range(64))+bytes(c.byte(source+i)for i in range(64,4608))
  slots=[0x3c00] # Only the isolated replay branch owns this scratch slot.
  c.run(8);before=observe();c.run(20);after=observe()
  for k in before:assert before[k]==after[k],('Paused image changed',enc,cycle,k)
  stem=ROOT/f'TEMPfolder/pause-replay-{enc}'
  stem.with_suffix('.asm').write_text(f' org $FF7E00\n move.w #$2700,sr\n lea (${slots[0]|0xff0000:X}).l,a0\n jsr (${address("BP_MD_Replay"):X}).l\n move.w #1,($FF7EFC).l\nStop: bra.s Stop\n')
  p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert p.returncode==0,p.stdout+p.stderr
  callback=stem.with_suffix('.bin').read_bytes()
  for i,b in enumerate(callback):c.byte(0x7e00+i,b)
  c.word(0x7efc,0);initial=save();raw=bytearray(initial);pos=12
  while pos+5<len(raw):
   kind,length=struct.unpack_from('<BI',raw,pos);pos+=5
   if kind==1:struct.pack_into('<I',raw,pos+64,0xff7e00);struct.pack_into('<I',raw,pos+68,0x2700);break
   pos+=length
  assert c.dll.retro_unserialize(C.create_string_buffer(bytes(raw)),n)
  for i,b in enumerate(owned):c.byte(0x3c00+i,b)
  c.run(2);assert c.word(0x7efc)==1
  replay=observe()
  for k in after:assert after[k]==replay[k],('Paused hardware differs from owned presented image',enc,cycle,k)
  assert c.dll.retro_unserialize(C.create_string_buffer(initial),n)
  c.buttons.add(3);c.run(2);c.buttons.clear()
  for _ in range(900):
   step()
   if c.word(0xf63a)==0 and c.word(0x7b82)==2 and c.word(0x7b84)!=epoch and long(0x7bb4)>5:break
  else:raise AssertionError(('Unpause did not resume fresh epoch',cycle,c.word(0xf63a),c.word(0x7b82),c.word(0x7b84),c.word(0xf5aa),c.word(0x7b80),c.word(0x7bac),c.word(0x7bce),c.byte(0xf5af),c.word(0xf604),c.word(0x7ed0)))
  rows.append(dict(cycle=cycle,injected_pending_state=hex(c.word(0x7ed6)),expected_ticket=expected,presented_ticket=ticket,old_epoch=epoch,new_epoch=c.word(0x7b84),hardware_equal=True))
 report=dict(passed=True,encounter=enc,main_capture=os.environ.get('BOSS_MAIN_CAPTURE')=='1',rom_sha256=hashlib.sha256(base_image).hexdigest(),instrumented_sha256=hashlib.sha256(image).hexdigest(),instrumentation='EndNative source boundary defers one MD capture and latches Start for the normal MainLoop PauseGame caller with pending NativeReady producer; pause drain call retains only presented header at7E80 and slot pointer at7EC0; host reconstructs untouched body, replaySlot0 exists only in saved-state branch restored before unpause; actual barrier unchanged',cycles=rows,checks=['latest NativeReady physically presented before drain','20 paused video frames stable','owned MD replay idempotent on all VRAM/CRAM/VSRAM/display registers','displayed 32X framebuffer and full CLUT stable','actual Start unpause fresh parked epoch'],excluded=['non-display DMA registers 19..23','NTSC speed'])
 (ROOT/f'TEMPfolder/test-boss-pause-image-{enc}.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main(int(sys.argv[1]));os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)


