"""Guide a nonrolling player into original live boss hazards, without boss edits."""
import hashlib,json,os,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address,wait_mapped_title
from boss_combat_entry import enter
ROOT=Path(__file__).resolve().parents[1]
STAGES={1:0x504,2:0x204,4:0x404,5:0x604,6:0x800,7:0x800}

def main(enc,mode,slot):
 image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);wait_mapped_title(c)
 c.word(0xff84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 owned=enter(c,STAGES[enc],enc);victim=0xd000+slot*74;other=0xd4a0 if not slot else 0xd000
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 assert ptr(victim),'Selected victim absent'
 c.word(victim+0x34,0);c.byte(0xfe2d,0);c.word(0xfe20,10)
 proxy=0xa280 if not slot else 0xa2c0;c.word(proxy+0x30,0)
 walk=address('id_Walk');roll=address('id_Roll');callback=address('CB_Actor');targets_seen=0;contact=None;classes=set()
 primary_gate=enc==2 and slot==16;primary_gate_contact=None;selector_trigger_frames=0
 if primary_gate:c.word(0xd034,0);c.word(0xa2b0,0)
 for frame in range(9600):
  if c.byte(0xff8d)!=enc:break
  actors=[a+8 for a in range(0xd940,0xf500,74)if ptr(a)==callback]
  rolling_trigger=False
  if enc==1:
   b=c.word(0x9e80+0x6a);targets=[b]if b and 6<=c.byte(b+0x25)<0x14 and c.byte(b+0x34)==255 else[]
  elif enc==2:targets=[a for a in actors if c.word(a+6)==0x110 and c.byte(a+0x24)==0x1a and c.byte(a+0x25)>=2]
  elif enc in(4,5):targets=[a for a in actors if c.word(a+6)==0x110 and c.byte(a+0x24)==({4:2,5:0x1e}[enc])]
  elif enc==6:
   targets=[a for a in actors if c.word(a+6)==0x110 and c.byte(a+0x24)==0xa and c.byte(a+0x25)>=6 and c.byte(a+0x22)>0 and c.byte(a+0x23)>0]
   if not targets:
    targets=[a for a in actors if c.word(a+6)==0x110 and c.byte(a+0x24)==0 and c.byte(a+0x25)==10 and c.byte(a+0x26)&14==8]
    rolling_trigger=bool(targets);selector_trigger_frames+=int(rolling_trigger)
  else:targets=[a for a in actors if c.word(a+6)==0x1c2c and(c.byte(a+0x2a)==0 or c.byte(a+0x2a)>=128)and 128<=c.word(a+8)<=896 and 128<=c.word(a+12)<=896]
  guided=0xd000 if primary_gate else victim;guided_proxy=0xa280 if primary_gate else proxy
  protected=0xd4a0 if primary_gate else other
  if ptr(protected):
   c.word(protected+0x34,127);c.word(protected+0x10,c.word(0xf700)+16);c.word(protected+0x14,c.word(0xf704)+130)
  if targets:
   b=targets[0];targets_seen+=1;classes.add(c.word(b+0x24));x,y=c.word(b+8),c.word(b+12)-8
   if enc==7:x=max(272,min(752,x));y=max(272,min(736,y-16))
   c.word(guided+0x10,x);c.word(guided+0x14,y);c.byte(guided+0x2a,(c.byte(guided+0x2a)&~4)|(6 if rolling_trigger else 2))
   c.byte(guided+0x20,roll if rolling_trigger else walk);c.byte(guided+0x1e,14 if rolling_trigger else 19);c.byte(guided+0x1f,7 if rolling_trigger else 9);c.word(guided+0x18,0);c.word(guided+0x1a,0x200)
   if enc!=1:
    c.word(guided_proxy+8,x);c.word(guided_proxy+10,0);c.word(guided_proxy+12,y);c.word(guided_proxy+14,0)
    c.byte(guided_proxy+0x25,(c.byte(guided_proxy+0x25)&~16)|(16 if rolling_trigger else 0));c.byte(guided_proxy+7,6 if rolling_trigger else 4)
  c.run(1)
  if primary_gate and c.byte(0xd005)==4 and c.word(0xd034)>0:
   primary_gate_contact=dict(frame=frame,routine=4,flash=c.word(0xd034));primary_gate=False
   c.word(victim+0x34,0);c.word(proxy+0x30,0);c.word(0xfe20,10)
   continue
  if c.byte(victim+5)==4 and c.word(victim+0x34)>0:
   contact=dict(frame=frame,routine=4,flash=c.word(victim+0x34),rings=c.word(0xfe20),xy=[c.word(victim+0x10),c.word(victim+0x14)]);break
  if c.byte(victim+5)>=6:break
 report=dict(passed=bool(contact),sha256=hashlib.sha256(image).hexdigest(),encounter=enc,mode=mode,victim_slot=slot,
             owned_entry=owned,real_live_source_damage=contact,visible_target_frames=targets_seen,classes=sorted(classes),
             guided_native_and_proxy_player_pose_only=True,other_player_protected_and_placed_away=True,
             boss_health_phases_cooldowns_not_edited=True,drawing_enabled=True,performance_not_tested=True,
             final_player_routine=c.byte(victim+5),final_player_flash=c.word(victim+0x34),
             final_player_xy=[c.word(victim+0x10),c.word(victim+0x14)],frames=frame+1,
             BBZ_real_primary_contact_before_partner=primary_gate_contact,player_rings_replenished_between_BBZ_contacts=bool(primary_gate_contact),selector_real_rolling_trigger_frames=selector_trigger_frames,
             final_actors=[dict(a=a,id=c.word(a+6),state=c.word(a+0x24),xy=[c.word(a+8),c.word(a+12)])for a in actors])
 (ROOT/f'32x/generated/test-boss-incoming-damage-{enc}-{mode}-{slot}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
 assert contact,report
 os._exit(0)

if __name__=='__main__':
 try:main(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])if len(sys.argv)>3 else 0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
