"""BeginUpdate-only MainCapture no-op timing; no state saves/acceptance claim."""
import hashlib,json,os,statistics,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from test_level_entry import request_stage
R=Path(__file__).resolve().parents[1]
def patch(raw,which):
 image=bytearray(raw);base=0x95000;lo=address('BPN_BeginUpdate');hi=address('BPN_EndUpdate');target=address('CBMD_MainCapture'if which=='capture'else'BPN_Pump')
 if which=='capture':
  needle=struct.pack('>HI',0x4eb9,target);sites=[a for a in range(lo,hi,2)if image[a:a+6]==needle];assert len(sites)==1;site=sites[0];image[site:site+6]=struct.pack('>HI',0x4eb9,base)
 else:
  sites=[a for a in range(lo,hi,2)if image[a:a+2]==bytes.fromhex('6000')and a+2+struct.unpack_from('>h',image,a+2)[0]==target];assert len(sites)==1;site=sites[0];assert image[site+4:site+6]==bytes.fromhex('4e75');image[site:site+4]=bytes.fromhex('4eb8f5c0')
 source=f''' org ${base:X}
 move.w sr,-(sp)
 movem.l d0/a0-a1,-(sp)
 ori.w #$700,sr
 lea ($FFFF7C60).l,a1
 addq.l #1,($FFFF7C7C).l
 move.w ($FFFF7C7E).l,(a1)+
 move.w ($FFFFFE0E).w,(a1)+
 move.w ($FFFF7BE6).l,(a1)+
 move.w ($FFFF7BE0).l,(a1)+
 move.w ($A1512A).l,(a1)+
 move.w ($FFFF3C00).l,(a1)+
 move.w ($C00008).l,(a1)+
 movem.l (sp)+,d0/a0-a1
 move.w (sp)+,sr
 jsr (${target:X}).l
 move.w sr,-(sp)
 movem.l d0/a0-a1,-(sp)
 ori.w #$700,sr
 move.w ($C00008).l,($FFFF7C6E).l
 move.w ($FFFFFE0E).w,($FFFF7C70).l
 move.w ($FFFF7BE6).l,($FFFF7C72).l
 move.w ($FFFF7BE0).l,($FFFF7C74).l
 move.w ($A1512A).l,($FFFF7C76).l
 move.w ($FFFF7BCE).l,($FFFF7C78).l
 move.w ($FFFF4E00).l,($FFFF7C7A).l
 move.w ($FFFF7C40).l,d0
 andi.w #32,d0
 eori.w #32,d0
 lea ($FFFF7C00).l,a0
 adda.w d0,a0
 lea ($FFFF7C60).l,a1
 move.l (a1)+,(a0)+
 move.l (a1)+,(a0)+
 move.l (a1)+,(a0)+
 move.l (a1)+,(a0)+
 move.l (a1)+,(a0)+
 move.l (a1)+,(a0)+
 move.l (a1)+,(a0)+
 move.l (a1)+,(a0)+
 move.w d0,($FFFF7C40).l
 movem.l (sp)+,d0/a0-a1
 move.w (sp)+,sr
 rts
'''
 stem=R/f'TEMPfolder/end-split-{which}-{os.getpid()}';stem.with_suffix('.asm').write_text(source);p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not p.returncode,p.stdout+p.stderr
 code=stem.with_suffix('.bin').read_bytes();assert image[base:base+len(code)]==b'\xff'*len(code);image[base:base+len(code)]=code;struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);return bytes(image)
def phase(hv):
 v=hv>>8;h=hv&255
 if h>=228:h-=45
 # NTSC repeats E5..EA after EA: those six values carry±6line ambiguity.
 line=v+(6 if v>234 else 0)
 return ((line-224)%262)+h/211

def main(enc,which,frames=1800):
 raw=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();image=patch(raw,which);em.test_rom=lambda:image;c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720)
 if which=='pump':
  for i,b in enumerate(struct.pack('>HI',0x4ef9,0x95000)):c.byte(0xf5c0+i,b)
 c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 c.word(0xf5ac,2);request_stage(c,{3:0x304,5:0x604}[enc],encounter=enc)
 for _ in range(600):c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
 c.word(0x7bda,1);c.byte(0x7d79,1);c.word(0x7c7c,0);c.word(0x7c7e,0)
 for _ in range(480):c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
 assert c.word(0x7b82)==2 and not c.word(0x7bac),(c.word(0x7b82),c.word(0x7bac),c.word(0x7bce),c.word(0x7be6),c.word(0x7be0),c.word(0x7be2),c.byte(0xf600),c.byte(0xff8d),c.word(0x7d78))
 ring=address('RingLoss');rows={};bursts=peak=0;start=c.word(0xfe04);start_calls=c.word(0x7c7c)*65536+c.word(0x7c7e)
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 for video in range(frames):
  if video%300==0:
   a=next(a for a in range(0xd940,0xf500,74)if not ptr(a))
   for i in range(74):c.byte(a+i,0)
   c.word(a,ring>>16);c.word(a+2,ring);c.word(a+16,c.word(0xd010));c.word(a+20,c.word(0xd014)-24);c.word(0xfe20,99);bursts+=1
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
  ix=c.word(0x7c40);assert ix in(0,32);a=0x7c00+ix;w=[c.word(a+i*2)for i in range(16)]
  delta=((w[8]-w[1])&65535)*262+phase(w[7])-phase(w[6])
  row=dict(video=video,native=w[0],start_irq=w[1],start_hv=hex(w[6]),end_irq=w[8],end_hv=hex(w[7]),approx_lines=delta,fifo_before=w[2],fifo_after=w[9],cursor_before=w[3],cursor_after=w[10],ack_before=hex(w[4]),ack_after=hex(w[11]),slot0_state=w[5],slot1_state=w[13],transport=hex(w[12]))
  if w[0]:rows[w[0]]=row
  peak=max(peak,sum(ptr(a)==ring for a in range(0xd940,0xf500,74)))
 valid=[r for r in rows.values()if 0<=r['approx_lines']<200];same=[r for r in valid if r['start_irq']==r['end_irq']and(int(r['start_hv'],16)>>8)<224 and(int(r['end_hv'],16)>>8)<224]
 report=dict(diagnostic_only=True,begin_capture_calls=(c.word(0x7c7c)*65536+c.word(0x7c7e)-start_calls)&0xffffffff,rom_sha256=hashlib.sha256(raw).hexdigest(),instrumented_sha256=hashlib.sha256(image).hexdigest(),encounter=enc,scope='BPN_BeginUpdate MainCapture callsite only',function=which,state_saves=0,video_frames=frames,native_updates=(c.word(0xfe04)-start)&65535,bursts=bursts,peak_real_ring_actors=peak,samples=len(rows),median_approx_lines=statistics.median(r['approx_lines']for r in valid),median_active_noIRQ_lines=statistics.median(r['approx_lines']for r in same)if same else None,active_noIRQ_samples=len(same),IRQ_cross_samples=sum(r['start_irq']!=r['end_irq']for r in valid),ntsc_repeated_E5_EA_uncertainty_up_to6lines=True,wrapper_overhead_included=True,rows=list(rows.values()))
 (R/f'32x/generated/probe-begin-capture-{enc}-{which}-{hashlib.sha256(raw).hexdigest()[:8]}.json').write_text(json.dumps(report,indent=2));print(json.dumps({k:v for k,v in report.items()if k!='rows'}),flush=True)
if __name__=='__main__':
 try:main(int(sys.argv[1]),sys.argv[2],int(sys.argv[3])if len(sys.argv)>3 else 1800);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
