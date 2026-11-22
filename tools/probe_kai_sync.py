"""Guided real collisions; boss health, cooldowns and phases are never edited."""
import hashlib,json,os,struct,sys,traceback
from pathlib import Path
import test_sound as em
from boss_combat_timing import selected as timing_selected
from test_32x_sonic import address
ROOT=Path(__file__).resolve().parents[1]
def main(encounter):
 raw=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();image=bytearray(raw)
 diagnostic=os.environ.get('BOSS_DIAGNOSTIC_NO_QUEUE')=='1'
 if diagnostic:
  at=address('CB_Queue');image[at:at+2]=bytes.fromhex('4e75')
  struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)

 # Diagnostic observer copies the original first instruction after recording.
 hook=ROOT/'TEMPfolder/kai-sync-observer'
 hook.with_suffix('.asm').write_text(f""" org $3AFF00
 movem.l d0/a2,-(sp)
 cmpa.w #$A280,a0
 bne.s skip
 moveq #0,d0
 move.b ($FFFF9C7F).w,d0
 andi.w #7,d0
 lsl.w #4,d0
 lea ($FFFF9C00).w,a2
 adda.w d0,a2
 move.w $10(a1),(a2)+
 move.w $14(a1),(a2)+
 move.w 8(a0),(a2)+
 move.w $C(a0),(a2)+
 move.w a1,(a2)+
 move.w ($FFFFFE04).w,(a2)+
 move.w a6,(a2)+
 addq.b #1,($FFFF9C7F).w
skip: movem.l (sp)+,d0/a2
 move.l $10(a1),8(a0)
 jmp (${address('CB_SyncOne')+6:X}).l
""")
 import subprocess
 p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(hook.with_suffix('.asm'))+','+str(hook.with_suffix('.bin'))],capture_output=True);assert not p.returncode,p.stdout+p.stderr
 blob=hook.with_suffix('.bin').read_bytes();assert set(image[0x3aff00:0x3aff00+len(blob)])=={255}
 image[0x3aff00:0x3aff00+len(blob)]=blob;struct.pack_into('>HI',image,address('CB_SyncOne'),0x4ef9,0x3aff00)
 struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 em.test_rom=lambda:bytes(image)
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
 c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.word(0xff84,0 if int(os.environ.get("BOSS_TEST_MODE","1"))>=6 else int(os.environ.get("BOSS_TEST_MODE","1")));c.byte(0xff97,int(os.environ.get("BOSS_TEST_MODE","1")) if int(os.environ.get("BOSS_TEST_MODE","1"))>=6 else 0);c.byte(0xffe3,0);c.word(0xfff6,0);c.byte(0xffcd,0);c.word(0xff00,0)
 for a in (0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 c.byte(0xff8d,encounter);c.word(0xfe10,0x800);c.word(0xfe02,1)
 callback=address('CB_Actor');roll=address('id_Roll');work=address('CB_Work')&65535
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 hits=[];states=[];lasthealth=None;laststate=None;finished=False;targetframes=0;icon_peak=0;icon_counts=[];last_icon_count=None
 last_update=0;resets=0;dead_frames=0;restart_frames=0
 timing=timing_selected(c,encounter)
 for frame in range(int(os.environ.get('BOSS_TEST_FRAMES','24000'))):
  c.word(0xd034,127);c.word(0xd4d4,123)
  actors=[a+8 for a in range(0xd940,0xf500,74)if ptr(a)==callback]
  if encounter==7:
   roots=[a for a in actors if c.word(a+6)==0x10]
   targets=[a for a in actors if c.word(a+6)==0x1c2c and (c.byte(a+0x2a)==0 or c.byte(a+0x2a)>=128)and 128<=c.word(a+8)<=896 and 128<=c.word(a+12)<=896]
   if roots:
    root=roots[0];health=c.word(root+0x30);state=c.word(root+0x26)
    if state!=laststate:states.append(dict(frame=frame,state=state,health=health));laststate=state
    if lasthealth is not None and health!=lasthealth:hits.append(dict(frame=frame,before=lasthealth,after=health,state=state))
    lasthealth=health
  else:
   icon_count=sum(bool(c.word(work+i))for i in range(4,14,2))
   icon_peak=max(icon_peak,icon_count)
   if icon_count!=last_icon_count:
    icon_counts.append(dict(frame=frame,icons=icon_count));last_icon_count=icon_count
   targets=[a for a in actors if c.word(a+6)==0x110 and c.byte(a+0x24)==0 and c.byte(a+0x25)==10 and c.byte(a+0x26)&14==6]
   snapshot=sorted(set(c.word(a+0x24)for a in actors))
   if snapshot!=laststate:
    if frame%60==0:states.append(dict(frame=frame,classes=snapshot));laststate=snapshot
  if targets and c.byte(0xf600)==12 and c.byte(0xff8d)==encounter and c.byte(0xd005)==2 and not c.word(0xfe02):
   b=targets[0];targetframes+=1
   tx,ty=c.word(b+8),c.word(b+12)-8
   if encounter==7:tx=max(272,min(752,tx));ty=max(272,min(736,ty-16))
   c.word(0xd010,tx);c.word(0xd014,ty)
   c.byte(0xd02a,c.byte(0xd02a)|6);c.byte(0xd01e,14);c.byte(0xd01f,7);c.byte(0xd020,roll)
   c.word(0xd018,0);c.word(0xd01a,0x200)
  if timing:timing.prepare_burst(bool(hits))
  c.run(1)
  if encounter==7 and frame==1700:print("SYNCLOG",[([c.word(0x9c00+i*16+j)for j in range(0,14,2)])for i in range(8)],"field",c.word((c.word(0x9ee4)+0x36)&65535),"bounds",[c.word(a)for a in range(0xf728,0xf730,2)],"lock",[c.byte(a)for a in(0xf7c8,0xf7cc,0xf7c9)],flush=True)
  if encounter==7 and 1699<frame<1701 and targets:print('WINDOW',c.byte(0xf600),c.byte(0xd005),c.word(0xfe02),locals().get('tx'),locals().get('ty'),frame,[(c.word(a+8),c.word(a+12),c.byte(a+0x2a),c.byte(a+0x22),c.byte(a+0x23))for a in targets], 'P',[c.word(0xd010),c.word(0xd014),c.byte(0xd020),c.byte(0xd02a)],'PROXY',[c.word(0xa288),c.word(0xa28c),c.byte(0xa2a5)],flush=True)
  update=c.word(0xfe04)
  if update<last_update:resets+=1
  last_update=update;dead_frames+=int(c.byte(0xd005)>=6);restart_frames+=int(bool(c.word(0xfe02)))
  if os.environ.get('BOSS_TRACE')=='1'and frame<500 and (frame%30==0 or c.byte(0xd005)>=6):print('TRACE',frame,update,c.byte(0xd005),[c.word(0xd010),c.word(0xd014)],c.byte(0xfe12),c.word(0xfe02),flush=True)
  if timing:timing.sample(laststate)
  if frame>300 and c.byte(0xff8d)!=encounter:finished=True;break
 report=dict(mode=int(os.environ.get("BOSS_TEST_MODE","1")),selected_placeholder_identity=c.byte(0xff97),rom_sha256=hashlib.sha256(raw).hexdigest(),encounter=encounter,frames=frame+1,
  diagnostic_drawing_disabled=diagnostic,real_collisions=True,boss_health_and_phases_not_modified=True,guided_target_frames=targetframes,
  original_icon_peak=icon_peak,icon_lifecycle=icon_counts,health_changes=hits,states=states,encounter_exit=finished,final_encounter=c.byte(0xff8d),
  final_work=[c.word(work+i)for i in range(0,32,2)],
  actors=[dict(a=a,id=c.word(a+6),class_=c.word(a+0x24),phase=c.word(a+0x26),health=c.word(a+0x30),cooldown=c.word(a+0x2a),xy=[c.word(a+8),c.word(a+12)])for a in actors],
  update_counter_resets=resets,dead_frames=dead_frames,restart_frames=restart_frames,final_player_xy=[c.word(0xd010),c.word(0xd014)],native_updates=c.word(0xfe04),renderer_words=[c.word(a)for a in (0xf580,0xf582,0xf584,0xf59a,0xf59c,0xf59e,0xf5b0,0xf5b2)],
  timing_and_visuals_not_established=True)
 (ROOT/f'32x/generated/test-endgame-combat-{encounter}.json').write_text(json.dumps(report,indent=2)+'\n')
 (ROOT/f'32x/generated/test-endgame-combat-{encounter}-mode-{report["mode"]}.json').write_text(json.dumps(report,indent=2)+'\n')
 if timing:
  report['busy_timing']=timing.result()
  (ROOT/f'32x/generated/test-endgame-busy-timing-{encounter}.json').write_text(json.dumps(report,indent=2)+'\n')
  assert report['busy_timing']['passed'],report['busy_timing']
 print(json.dumps(report),flush=True)
 assert finished and targetframes>0 and (encounter==7 or icon_peak==5),report
if __name__=='__main__':
 try:main(int(sys.argv[1]));sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)

