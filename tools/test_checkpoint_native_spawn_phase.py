"""Compare external-RAM and real RingLoss-callback spawning without timing relaxations.
This is an independent diagnostic; the shipping checkpoint timing test is untouched.
"""
import hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_mm_32x as t
ROOT=t.ROOT

def scenario(kind='native',region='auto',mode=3,shield=True,act=1,time=0):
 assert kind in('native','external');original_core=t.core;original_state=t.RenderState
 meta=dict(kind=kind,armed=False,added=False,address=0,shield_address=0,native_visible=0,packet_visible=0,shield_packets=0,shield_native_visible=0,spawn_callback_runs=0)
 ring=t.address('RingLoss');lamp=t.address('Lamppost');shield_handler=t.address('ShieldItem');free=t.address('FindFreeObj')
 asm=f""" org $FFA400
 move.l #${ring:X},(a0)
 movem.l d0-d7/a0-a6,-(sp)
 jsr (${free:X}).l
 bne.w noCheckpoint
 movea.l a1,a2
 moveq #0,d0
 moveq #17,d1
clearCheckpoint:
 move.l d0,(a2)+
 dbf d1,clearCheckpoint
 move.w d0,(a2)
 move.l #${lamp:X},(a1)
 move.w ($FFFFF700).w,d0
 addi.w #224,d0
 move.w d0,$10(a1)
 move.w d0,($FFFFA3E0).w
 move.w ($FFFFF704).w,d0
 addi.w #112,d0
 move.w d0,$14(a1)
 move.w d0,($FFFFA3E2).w
 move.b #31,$2C(a1)
 move.w a1,($FFFFA3F0).w
noCheckpoint:
"""
 if shield:asm+=f""" jsr (${free:X}).l
 bne.w noShield
 movea.l a1,a2
 moveq #0,d0
 moveq #17,d1
clearShield:
 move.l d0,(a2)+
 dbf d1,clearShield
 move.w d0,(a2)
 move.l #${shield_handler:X},(a1)
 move.b #1,($FFFFFE2C).w
 move.w a1,($FFFFA3F2).w
noShield:
"""
 asm+=f""" addq.w #1,($FFFFA3FE).w
 movem.l (sp)+,d0-d7/a0-a6
 jmp (${ring:X}).l
"""
 stem=ROOT/f'TEMPfolder/checkpoint-native-spawn-{region}-mode{mode}';stem.with_suffix('.asm').write_text(asm)
 proc=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not proc.returncode,proc.stdout+proc.stderr;payload=stem.with_suffix('.bin').read_bytes()
 class State(original_state):
  def sample(self):
   result=super().sample()
   if not meta['added']:return result
   raw=self.buffer.raw;at=12
   while at+5<self.size:
    k,n=struct.unpack_from('<BI',raw,at);at+=5
    if k==36:
     d=raw[at:at+n];q=self.labels['ObjectFrameCount'];count=int.from_bytes(bytes((d[q+1],d[q],d[q+3],d[q+2])),'big');tags=[]
     for i in range(count):q=self.labels['ObjectFrame']+i*6+4;tags.append(d[q+1]<<8|d[q])
     meta['packet_visible']+=any((tag&0xc000)==0 and 13<=tag&255<=17 for tag in tags)
     meta['shield_packets']+=any(tag&0xc000==0x4000 and 136<=tag&255<=141 for tag in tags);break
    at+=n
   return result
 def patched(*a,**kw):
  c=original_core(*a,**kw);run=c.run
  for i,value in enumerate(payload):c.byte(0xa400+i,value)
  for a in(0xa3e0,0xa3e2,0xa3f0,0xa3f2,0xa3fe):c.word(a,0)
  def step(n):
   if n==1 and not meta['armed'] and c.word(0xfe20)==99:
    meta['armed']=True;meta['start_camera']=[c.word(0xf700),c.word(0xf704)];meta['arm_native_frame']=c.word(0xfe04)
    slots=range(0xd940,0xf500,74)
    if kind=='native':
     burst=next(a for a in slots if(c.word(a)<<16|c.word(a+2))==ring and c.byte(a+5)==0);meta['burst_address']=burst;t.long(c,burst,0xffa400)
    else:
     p=next(a for a in slots if not(c.word(a)or c.word(a+2)));t.blank(c,p);t.long(c,p,lamp);c.word(p+16,c.word(0xf700)+224);c.word(p+20,c.word(0xf704)+112);c.byte(p+0x2c,31);meta['added']=True;meta['address']=p;meta['spawn_xy']=[c.word(p+16),c.word(p+20)]
     if shield:
      p=next(a for a in slots if not(c.word(a)or c.word(a+2)));t.blank(c,p);t.long(c,p,shield_handler);c.byte(0xfe2c,1);meta['shield_address']=p
   result=run(n)
   if kind=='native' and meta['armed']:
    meta['spawn_callback_runs']=c.word(0xa3fe)
    if meta['spawn_callback_runs']:
     meta['added']=True;meta['address']=c.word(0xa3f0);meta['shield_address']=c.word(0xa3f2);meta['spawn_xy']=[c.word(0xa3e0),c.word(0xa3e2)]
   if n==1 and meta['added']:
    meta['native_visible']+=bool(c.byte(meta['address']+4)&0x80)
    if shield and meta['shield_address']:meta['shield_native_visible']+=bool(c.byte(meta['shield_address']+4)&0x80)
   return result
  c.run=step;return c
 t.core=patched;t.RenderState=State;failure=None
 try:result=t.busy(region,act,mode,False,30,time)
 except AssertionError as error:
  failure=str(error);result=json.loads((t.OUT/f'test-mm-busy-{region}-level{act+1}-mode{mode}-time{time}.json').read_text())
 finally:t.core=original_core;t.RenderState=original_state
 result.update(spawn_fixture=meta,shield=shield,original_timing_assertion_failure=failure)
 strict=(result['gameplay_updates']>=598 and result['longest_renderer_hold']<=1 and result['peak_rings']==32 and result['original_frames']>=100 and result['original_render_frames']>=100 and result['active_player_frames']>=598 and result['submitted_visible_actor_frames']>=598 and result['visible_pose_packet_frames']>=598 and meta['native_visible']>=598 and meta['packet_visible']>=598 and(not shield or(meta['shield_packets']>=598 and meta['shield_native_visible']>=598)))
 result['unchanged_strict_checks_passed']=strict
 (t.OUT/f'test-checkpoint-native-spawn-{kind}-{region}-mode{mode}-act{act+1}-time{time}-shield{int(shield)}.json').write_text(json.dumps(result,indent=2)+'\n');print('REPORT '+json.dumps(result),flush=True)
 assert meta['added'] and(kind!='native'or meta['spawn_callback_runs']==1),'Native fixture did not execute one allocation callback'
 return result
if __name__=='__main__':
 try:
  result=scenario(sys.argv[1]if len(sys.argv)>1 else'native',sys.argv[2]if len(sys.argv)>2 else'auto',int(sys.argv[3])if len(sys.argv)>3 else 3,bool(int(sys.argv[4]))if len(sys.argv)>4 else True)
  os._exit(0 if result['unchanged_strict_checks_passed']else 1)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
