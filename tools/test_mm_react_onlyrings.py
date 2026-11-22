"""Native reference comparison for MM all-ring pickup-delay cache rejection."""
import functools,hashlib,itertools,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_mm_32x as t
ROOT=t.ROOT;t.address=functools.lru_cache(None)(t.address)
def scenario():
 c=t.core('auto',1);p=0xd000;q=0xd4a0;nodes=[0xd940+i*74 for i in range(8)];flag=t.address('v_react_primary_onlyrings')&65535
 c.byte(0xf744,1);c.word(0xf700,840);c.word(0xf704,1888)
 for a in (p,q):t.long(c,a,t.address('TTZ_Return'))
 c.run(4)
 codes=[]
 for enabled in (False,True):
  force='' if enabled else f'clr.b (${flag|0xff0000:X}).l'
  asm=f''' org $FFA400
 move.l #${t.address('TTZ_Return'):X},(a0)
 movem.l d0-d7/a0-a6,-(sp)
 move.b ($FFFFF5C0).w,($FFFFFE10).w
 jsr (${t.address('BuildCollisionCandidates'):X}).l
 move.b (${flag|0xff0000:X}).l,($FFFFF5E1).w
 move.w (${t.address('v_react_primary'):X}).l,($FFFFF5E2).w
 move.w (${t.address('v_react_partner'):X}).l,($FFFFF5E4).w
 movem.l (sp)+,d0-d7/a0-a6
 move.b #5,($FFFFFE10).w
 {force}
 move.l a0,-(sp)
 move.l d7,-(sp)
 movea.w ($FFFFF5C6).w,a0
 move.w ($FFFFF5C2).w,d0
 add.w d0,16(a0)
 move.w ($FFFFF5C4).w,d0
 add.w d0,20(a0)
 jsr (${t.address('ReactToItem'):X}).l
 move.l (sp)+,d7
 movea.l (sp)+,a0
 move.b #1,($FFFFF5F0).w
wait:
 tst.b ($FFFFF5F0).w
 bne.s wait
 rts
'''
  path=ROOT/f'TEMPfolder/mm-react-onlyrings-{enabled}.asm';path.write_text(asm);pr=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',f'{path},{path.with_suffix(".bin")}'],capture_output=True);assert b'0 error(s)' in pr.stdout,pr.stdout+pr.stderr
  codes.append(path.with_suffix('.bin').read_bytes());assert len(codes[-1])<=128
 shapes={
  'rings_overlap':[(0x47,0,0),(0x47,8,0)],
  'rings_far_then_overlap':[(0x47,40,0),(0x47,0,0)],
  'ring_then_monitor':[(0x47,0,0),(0x46,0,0)],
  'monitor_then_ring':[(0x46,0,0),(0x47,0,0)],
  'far_ring_then_monitor':[(0x47,40,0),(0x46,0,0)],
  'ring_then_enemy':[(0x47,0,0),(0x0b,0,0)],
  'enemy_then_ring':[(0x0b,0,0),(0x47,0,0)],
  'far_enemy_then_ring':[(0x0b,40,0),(0x47,0,0)],
  'ring_then_hazard':[(0x47,0,0),(0x84,0,0)],
  'ring_then_special':[(0x47,0,0),(0xc7,0,0)],
  'excluded_monitor':[(0x47,0,0),(0x46,128,0)],
 }
 cases=[]
 for zone,flash,actor,name in itertools.product((5,3),(0,89,90,120),(p,q),shapes):cases.append((zone,flash,actor,name,shapes[name],0,0,0))
 # Movement invalidation must retain a monitor that lay outside the cache.
 for dx,dy in ((80,0),(0,80),(33,0),(0,33)):
  cases.append((5,120,p,'teleport_monitor',[(0x47,0,0),(0x46,dx,dy)],dx,dy,0))
 # A primary-only ring flag must never suppress the partner's monitor pass.
 cases.append((5,120,q,'partner_monitor',[(0x47,0,0),(0x46,256,0)],0,0,256))
 results=[]
 def actor(a,x,y,flash,anim):
  t.blank(c,a);t.long(c,a,t.address('TTZ_Return'));c.byte(a+5,2);c.byte(a+4,4);c.word(a+16,x);c.word(a+20,y);c.byte(a+0x1e,19 if a==p else 15);c.byte(a+0x1f,9);c.word(a+0x34,flash);c.byte(a+0x20,anim);c.byte(a+0x2c,0 if a==p else 1)
 for zone,flash,chosen,name,entries,dx,dy,qdx in cases:
  values=[]
  for code in codes:
   for a in range(0xd000,0xf500,74):t.blank(c,a)
   for off in range(0,32,2):c.word(0xf560+off,0)
   c.word(0xfe08,0);c.word(0xfe20,8);c.byte(0xfe2c,0);c.byte(0xfe2d,0);c.word(0xfe26,0);c.word(0xfe28,0);c.word(0xf7d0,0)
   anim=2 if 'monitor' in name else 0
   actor(p,1000,2000,flash,anim);actor(q,1000+qdx,2000,flash,anim)
   for a,(col,x,y) in zip(nodes,entries):
    t.long(c,a,t.address('TTZ_Return'));c.byte(a+4,0xc4);c.byte(a+5,2);c.byte(a+0x28,col);c.word(a+16,1000+x);c.word(a+20,2000+y);c.byte(a+7,16)
   c.byte(0xf5c0,zone);c.word(0xf5c2,dx);c.word(0xf5c4,dy);c.word(0xf5c6,chosen);c.byte(0xf5f0,0)
   for off,v in enumerate(code):c.byte(0xa400+off,v)
   t.long(c,p,0xffa400)
   for _ in range(5):
    c.run(1)
    if c.byte(0xf5f0):break
   assert c.byte(0xf5f0)==1,('Reference probe did not reach collision',name)
   state=bytes(c.byte(a+off) for a in (p,q,*nodes[:len(entries)]) for off in range(74))+bytes(c.byte(a) for a in (0xfe20,0xfe21,0xfe26,0xfe27,0xfe28,0xfe29,0xfe2c,0xfe2d))+bytes(c.byte(0xf7d0+off) for off in range(2))
   values.append((state,c.byte(0xf5e1),c.word(0xf5e2),c.word(0xf5e4)))
   c.byte(0xf5f0,0);c.run(3)
  assert values[0]==values[1],('Gameplay/candidate mismatch',zone,flash,hex(chosen),name,dx,dy,[(i,a,b) for i,(a,b) in enumerate(zip(values[0][0],values[1][0])) if a!=b][:12],values[0][1:],values[1][1:])
  # Assert meaningful baseline effects, not merely equality of two no-ops.
  snapshot=values[1][0];actor_offset=0 if chosen==p else 74
  node=lambda index,field:snapshot[148+index*74+field]
  if name in ('rings_overlap','rings_far_then_overlap'):
   index=0 if name=='rings_overlap' else 1
   assert node(index,5)==(4 if flash<90 else 2) and node(index,0x28)==(0 if flash<90 else 0x47),(name,'pickup-delay boundary',flash)
  if name in ('monitor_then_ring','far_ring_then_monitor') or name=='partner_monitor' or (name=='teleport_monitor' and (abs(dx)>32 or abs(dy)>32)):
   index=0 if name=='monitor_then_ring' else 1
   assert node(index,5)==4,(name,'monitor was not reached',flash)
  if name=='ring_then_monitor' and flash>=90:
   assert node(1,5)==2,'Skipping the first delayed ring exposed a later monitor'
  if name=='enemy_then_ring':
   assert snapshot[actor_offset+5]==(4 if flash==0 else 2) and node(1,5)==2,'Enemy-first overlap order changed'
  expected=1 if zone==5 and all(col==0x47 or abs(x)>56 or abs(y)>64 for col,x,y in entries) else 0
  if name=='partner_monitor':expected=1
  assert values[1][1]==expected,('Only-ring classification',name,zone,values[1][1],expected)
  results.append(dict(zone=zone,flash=flash,actor='primary' if chosen==p else 'partner',case=name,motion=[dx,dy],only_rings=values[1][1],primary_candidates=values[1][2],partner_candidates=values[1][3]))
 report=dict(result='PASS',cases=len(results),all_gameplay_state_equal=True,mixed_first_overlap_preserved=True,pickup_delay_thresholds=[0,89,90,120],partner_and_motion_guard_preserved=True,rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),vectors=results)
 (t.OUT/'test-mm-react-onlyrings.json').write_text(json.dumps(report,indent=2)+'\n');return {k:v for k,v in report.items() if k!='vectors'}
if __name__=='__main__':
 try:print('REPORT '+json.dumps(scenario()),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
