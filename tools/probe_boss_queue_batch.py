"""Fixed-input 16-call 68000 queue timing, diagnostic only (no state saves).

All batches start on active line64 and finish before blank. Identical setup
and wrapper instructions allow immutable old/new CPU cost comparison without
AI phase or per-frame actor inventory changes. Not a gameplay speed test.
"""
import hashlib,json,os,statistics,subprocess
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]

def linear(hv):
 h=hv&255
 return (hv>>8)*211+h-(45 if h>=228 else 0)

def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c;results=[]
 ram_labels={};ram_bytes=0;floor_ram_bytes=0
 if os.environ.get('BOSS_QUEUE_RAM')=='1':
  from boss_queue_ram_probe import install
  ram_labels,ram_bytes=install(c)
 for kind in os.environ.get('BOSS_QUEUE_BATCH_KINDS','raw,scaled,rect,record-changed,record-same').split(','):
  for j in range(64):c.byte(0xa800+j,0)
  c.byte(0xa805,128);c.byte(0xa804,0x70);c.byte(0xa813,86);c.word(0xa808,256);c.word(0xa80c,256)
  c.byte(0xa812,3 if kind=='rect' else 1 if kind=='scaled' else 0)
  c.word(0xa83c,384);c.word(0xa83e,256)
  if kind=='rect':
   c.byte(0xa821,3)
   for j,v in enumerate((0,0,32,0,32,32,0,32)):c.word(0xa830+j*2,v)
  c.byte(0xff8d,7 if kind=='floor' else 3);c.word(0x9cb4,0)
  symbol='CB_RingFloorDist' if kind=='floor' else 'EB_Record' if kind.startswith('record') else 'CB_Queue'
  target=ram_labels.get(symbol) or f.address(symbol)
  if kind=='floor':
   n.long(0xf796,f.address('CB_Kai_Primary'))
   if os.environ.get('BOSS_FLOOR_ZERO_PROTOTYPE')=='1':
    prefix=(R/'_inc/Chaotix Boss Ring Floor.asm').read_text().split('CB_RingFloorNative:')[0]
    prefix=prefix.replace('CB_RingFloorNative','PrototypeFallback')
    probe=R/f'TEMPfolder/floor-zero-batch-{os.getpid()}'
    probe.with_suffix('.asm').write_text(' include "Constants.asm"\n include "Variables.asm"\n'+f'CB_Kai_Primary: equ ${f.address("CB_Kai_Primary"):X}\n org $FFFFB800\n'+prefix+f'\nPrototypeFallback: jmp (${target:X}).l\n')
    p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(probe.with_suffix('.asm'))+','+str(probe.with_suffix('.bin'))],capture_output=True);assert not p.returncode,p.stdout+p.stderr
    floor_code=probe.with_suffix('.bin').read_bytes();floor_ram_bytes=len(floor_code)
    for j,b in enumerate(floor_code):c.byte(0xb800+j,b)
    target=0xffffb800
  setup=' move.l #$01000100,($FFFFC800).w\n move.w #$C480,($FFFFC804).w\n' if kind=='record-same' else ' clr.l ($FFFFC800).w\n clr.w ($FFFFC804).w\n'
  stem=R/f'TEMPfolder/queue-batch-{kind}-{os.getpid()}'
  stem.with_suffix('.asm').write_text(f''' org $FFFFA900
 move.w sr,-(sp)
 movem.l d0-d7/a0-a6,-(sp)
Sync:
 cmpi.b #64,($C00008).l
 bne.s Sync
 move.w ($C00008).l,($FFFFA3E0).w
 moveq #15,d7
Loop:
 clr.w ($FFFFF590).w
{setup} move.w #256,d4
 move.w #256,d5
 move.w #$C480,d2
 lea ($FFFFA800).w,a6
{' lea ($FFFFA800).w,a0' if kind=='floor' else ''}
 move.w d7,-(sp)
 jsr (${target:X}).l
 move.w (sp)+,d7
 dbf d7,Loop
 move.w ($C00008).l,($FFFFA3E2).w
 move.w d1,($FFFFA3E4).w
 movem.l (sp)+,d0-d7/a0-a6
 move.w (sp)+,ccr
 rts
''')
  p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not p.returncode,p.stdout+p.stderr
  for j,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa900+j,b)
  spans=[]
  for trial in range(12):
   regs=[0x11330000+i*0x10101 for i in range(15)];regs[13]=0xffffa900
   for j,v in enumerate(regs):n.long(0xa400+j*4,v)
   token=(c.word(0xa3d0)+1)&65535;c.word(0xa3d0,token)
   for _ in range(4):
    c.run(1)
    if c.word(0xa3d2)==token:break
   assert c.word(0xa3d2)==token
   start,end=c.word(0xa3e0),c.word(0xa3e2)
   assert start>>8==64 and 64<=end>>8<224,(kind,start,end)
   if kind=='floor':assert c.word(0xa3e4)==23,('empty-plane signed distance',c.word(0xa3e4))
   spans.append(linear(end)-linear(start))
  results.append(dict(kind=kind,calls_per_batch=16,median_H40_ticks=statistics.median(spans),median_scanlines=statistics.median(spans)/211,samples=spans))
 report=dict(diagnostic_only=True,state_saves=0,test_only_RAM_bytes=ram_bytes+floor_ram_bytes,no_shipping_RAM_ownership_claim=True,floor_zero_prototype=os.environ.get('BOSS_FLOOR_ZERO_PROTOTYPE')=='1',rom_sha256=hashlib.sha256(n.image).hexdigest(),results=results)
 suffix='-ram' if ram_bytes else ''
 if os.environ.get('BOSS_QUEUE_BATCH_KINDS'):suffix+='-'+os.environ['BOSS_QUEUE_BATCH_KINDS'].replace(',','-')
 if os.environ.get('BOSS_FLOOR_ZERO_PROTOTYPE')=='1':suffix+='-zero'
 out=R/f'TEMPfolder/queue-batch-{hashlib.sha256(n.image).hexdigest()[:8]}{suffix}.json'
 out.write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)

if __name__=='__main__':main()
