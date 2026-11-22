"""Read-only76 publication/GPU-obsolescence profiling; temporary code only."""
import os,sys,re,struct,subprocess,ctypes as C,json,hashlib
from pathlib import Path
R=Path.cwd();sys.path.insert(0,str(R/'tools'));import test_checkpoint_32x as q
ROM=R/'TEMPfolder/mm-release76.32x';L=R/'TEMPfolder/mm-release76.lst';S=R/'TEMPfolder/mm-release76-sh2.lst';os.environ.update(ENGINE_TEST_LISTING=str(L),ENGINE_TEST_SH2_LISTING=str(S))
q.t.LIST=L;q.t.address.cache_clear();a=q.t.address
sl=S.read_text()
def sh(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',sl,re.M)[1],16)
bg=sh('BGTexture');hook=bg+59944;diag=(hook+0x400+3)&~3
assert diag+0x240<=bg+64576
s=f''' org ${hook:X}
Hook:
 mov.l r2,@-r15
 mov.l r3,@-r15
 mov.l r4,@-r15
 mov.l r5,@-r15
 mov.l #$20004028,r1
 mov.w @r1,r4
 cmp/eq r14,r4
 bt Yes
 mov.w #$4000,r0
 xor r4,r0
 cmp/eq r14,r0
 bf No
 mov.l #$2000410A,r1
 mov.b @r1,r0
 tst #$80,r0
 bt No
Yes: mov #1,r5
 bra Record
 nop
No: mov #0,r5
Record:
 mov.l #${diag+0x20000000:X},r2
 mov.l @r2,r0
 tst r0,r0
 bt Done
 mov.l @(4,r2),r3
 mov r3,r0
 add #1,r0
 mov.l r0,@(4,r2)
 tst r5,r5
 bf Counted
 mov.l @(8,r2),r0
 add #1,r0
 mov.l r0,@(8,r2)
Counted:
 mov #32,r0
 cmp/hs r0,r3
 bt Done
 shll2 r3
 shll2 r3
 add #64,r2
 add r3,r2
 mov.w r14,@r2
 mov r4,r0
 mov.w r0,@(2,r2)
 mov.l #$2000410A,r1
 mov.w @r1,r0
 mov.w r0,@(4,r2)
 mov r5,r0
 mov.w r0,@(6,r2)
 mov.l #${sh('PresentedFrames'):X},r1
 mov.l @r1,r0
 mov.l r0,@(8,r2)
 mov.l #$FFFFFE12,r1
 mov.w @r1,r0
 mov.w r0,@(12,r2)
 mov.l #${sh('ObjectFrameCount'):X},r1
 mov.l @r1,r0
 mov.w r0,@(14,r2)
Done:
 mov r5,r0
 mov.l @r15+,r5
 mov.l @r15+,r4
 mov.l @r15+,r3
 mov.l @r15+,r2
 rts
 nop
 lits
'''
def shasm(text,name):
 p=R/'TEMPfolder'/name;p.with_suffix('.asm').write_text(text);z=subprocess.run([str(R/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(p.with_suffix('.asm').relative_to(R))+','+str(p.with_suffix('.bin').relative_to(R))],capture_output=True);assert not z.returncode,z.stdout+z.stderr;return p.with_suffix('.bin').read_bytes()
stub=shasm(s,'mm76-gpu-counter');jump=shasm(f' org ${sh("FrameStillCurrent"):X}\n mov.l Target,r0\n jmp @r0\n nop\n cnop 0,4\nTarget:dc.l ${hook:X}\n','mm76-gpu-jump');assert len(jump)==12
image=bytearray(ROM.read_bytes());start=a('Mars_Publish')+4;assert image[start:start+2]==bytes.fromhex('0c78');prefix=bytes(image[start:start+6]);end=image.find(bytes.fromhex('33c100a15128'),a('Mars_Publish'),a('Mars_SendStage'));assert end>=0
native=f''' org $7F000
Start:
 movem.l d0/a0,-(sp)
 cmpi.w #$D1A6,($FF7400).l
 bne.s startDone
 moveq #0,d0
 move.w ($FF7402).l,d0
 cmpi.w #32,d0
 bhs.s startDone
 lsl.w #4,d0
 lea ($FF7440).l,a0
 adda.w d0,a0
 move.w ($C00008).l,(a0)+
 move.w ($FFFFFE04).w,(a0)+
 move.w ($A15128).l,(a0)+
 move.w (${a('v_mars_seq'):X}).l,(a0)+
startDone:
 movem.l (sp)+,d0/a0
 dc.b {','.join('$%02X'%v for v in prefix)}
 rts
 org $7F100
End:
 move.w d1,($A15128).l
 movem.l d0/a0,-(sp)
 cmpi.w #$D1A6,($FF7400).l
 bne.s endDone
 moveq #0,d0
 move.w ($FF7402).l,d0
 cmpi.w #32,d0
 bhs.s endDone
 lsl.w #4,d0
 lea ($FF7448).l,a0
 adda.w d0,a0
 move.w ($C00008).l,(a0)+
 move.w ($A15128).l,(a0)+
 move.w (${a('v_mars_publishcount'):X}).l,(a0)+
 clr.w (a0)
 addq.w #1,($FF7402).l
endDone:
 movem.l (sp)+,d0/a0
 rts
''';p=R/'TEMPfolder/mm76-native-hv';p.with_suffix('.asm').write_text(native);z=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(p.with_suffix('.asm').relative_to(R))+','+str(p.with_suffix('.bin').relative_to(R))],capture_output=True);assert not z.returncode,z.stdout
nb=p.with_suffix('.bin').read_bytes();assert image[0x7f000:0x7f000+len(nb)]==b'\xff'*len(nb);image[0x7f000:0x7f000+len(nb)]=nb;struct.pack_into('>HI',image,start,0x4eb9,0x7f000);struct.pack_into('>HI',image,end,0x4eb9,0x7f100);struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);probe=R/'TEMPfolder/mm76-phase-profile.32x';probe.write_bytes(image);q.t.ROM=probe
# Snapshot edits do not advance emulated time. Main shader hook is installed
# after MM load, before the existing30frame warmup; RAM activation is atburst.
def edit(c,activate=False):
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();b=C.create_string_buffer(size);assert c.dll.retro_serialize(b,size);raw=bytearray(b.raw);at=12
 while at+5<size:
  kind,n=struct.unpack_from('<BI',raw,at);at+=5
  if kind==36:
   data=raw[at:at+n];ram=bytearray(n);ram[::2]=data[1::2];ram[1::2]=data[::2]
   if not activate:
    cache=struct.unpack_from('>I',ram,sh('SSZCachedEnd')&0x3ffff)[0];assert cache<=22528,cache
    ram[hook&0x3ffff:(hook&0x3ffff)+len(stub)]=stub;ram[sh('FrameStillCurrent')&0x3ffff:(sh('FrameStillCurrent')&0x3ffff)+len(jump)]=jump
   ram[diag&0x3ffff:(diag&0x3ffff)+0x240]=bytes(0x240)
   if activate:struct.pack_into('>I',ram,diag&0x3ffff,1)
   data=bytearray(n);data[::2]=ram[1::2];data[1::2]=ram[::2];raw[at:at+n]=data;break
  at+=n
 assert c.dll.retro_unserialize(C.create_string_buffer(bytes(raw)),size)
oldcore=q.t.core;seen=[];timeline=[];active=False
class State(q.t.RenderState):
 def sample(self):
  result=super().sample()
  if active and len(timeline)<16:
   data=self.buffer.raw;at=12
   while at+5<len(data):
    k,n=struct.unpack_from('<BI',data,at);at+=5
    if k==36:
     d=data[at:at+n];ram=bytearray(n);ram[::2]=d[1::2];ram[1::2]=d[::2];timeline.append(dict(video_sample=len(timeline),native_update=self.core.word(0xfe04),native_publish=self.core.word(a('v_mars_publishcount')&65535),gpu_attempts=struct.unpack_from('>I',ram,(diag&0x3ffff)+4)[0],gpu_failed=struct.unpack_from('>I',ram,(diag&0x3ffff)+8)[0],presented=result[0]));break
    at+=n
  return result
q.t.RenderState=State
def core(*args,**kwargs):
 global active
 c=oldcore(*args,**kwargs);edit(c);seen.append(c);run=c.run
 def step(n):
  global active
  if n==1 and not active and c.word(0xfe20)==99:
   c.word(0x7400,0xD1A6);c.word(0x7402,0);edit(c,True);active=True
  return run(n)
 c.run=step;return c
q.t.core=core
if len(sys.argv)>1 and sys.argv[1]=='offscreen':
 import inspect
 src=inspect.getsource(q.busy).replace('c.word(p+16,c.word(0xf700)+224)','c.word(p+16,c.word(0xf700)-256)');exec(src,q.__dict__)
try:q.busy('auto',3,1,0,True)
except AssertionError as e:print('BUSY',str(e),flush=True)
c=seen[-1];state=State(c);state.sample();raw=state.buffer.raw;at=12
while at+5<len(raw):
 k,n=struct.unpack_from('<BI',raw,at);at+=5
 if k==36:
  d=raw[at:at+n];ram=bytearray(n);ram[::2]=d[1::2];ram[1::2]=d[::2];break
 at+=n
cache_end=struct.unpack_from('>I',ram,sh('SSZCachedEnd')&0x3ffff)[0];assert cache_end<=22528,cache_end
records=[dict(zip(('old_tag','current_tag','blank_status','accepted','presented_before','sh2_frc','object_count'),struct.unpack_from('>4HI2H',ram,(diag&0x3ffff)+64+i*16)))for i in range(min(32,struct.unpack_from('>I',ram,(diag&0x3ffff)+4)[0]))]
hv=[dict(zip(('hv_entry','native_frame','comm_entry','seq_entry','hv_final','comm_final','pub_before','reserved'),[c.word(0x7440+i*16+j*2)for j in range(8)]))for i in range(min(32,c.word(0x7402)))]
report=dict(case=sys.argv[1]if len(sys.argv)>1 else'onscreen',baseline_sha256=hashlib.sha256(ROM.read_bytes()).hexdigest(),instrumented_sha256=hashlib.sha256(image).hexdigest(),timeline=timeline,gpu_attempts=struct.unpack_from('>I',ram,(diag&0x3ffff)+4)[0],gpu_failed=struct.unpack_from('>I',ram,(diag&0x3ffff)+8)[0],gpu_first_records=records,native_hv_first_publications=hv,decoded_cache_end_bytes=cache_end,diagnostic_hook_bytes=len(stub),diagnostic_tail_start=hex(hook),diagnostic_ram=hex(diag))
p=R/f'32x/generated/mm76-phase-{report["case"]}.json';p.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True);os._exit(0)



