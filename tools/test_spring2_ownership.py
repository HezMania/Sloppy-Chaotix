"""Actual native spring -> legacy platform -> old-spring ownership transfer."""
import hashlib,itertools,json,os,subprocess,sys,traceback
from pathlib import Path
import test_spring2 as t
ROOT=Path(__file__).resolve().parents[1]

def scenario(region='auto'):
 n=t.Native(region);c=n.c;lookup=t.address
 # Call production SolidObject with explicit standard platform geometry.
 stem=ROOT/f'TEMPfolder/spring-legacy-transfer-{os.getpid()}'
 stem.with_suffix('.asm').write_text(f''' org $FFFFA700
 moveq #43,d1
 moveq #16,d2
 moveq #17,d3
 move.w #1000,d4
 jmp (${lookup('SolidObject'):X}).l
''')
 p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not p.returncode,p.stdout+p.stderr
 for i,v in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xA700+i,v)
 t.address=lambda name:0xFFFFA700 if name=='SpringOwnership_Legacy'else lookup(name)
 shapes=(('horizontal_right',3072,0,0,14),('horizontal_left',-3072,0,0,14),('down',0,3072,0,8),('diagonal_right_lowface',2703,-2704,-12,16),('diagonal_left_lowface',-2704,-2704,12,16))
 cases=0;stale=0;valid=0
 for actor,height,owner,shape in itertools.product((t.P,t.Q),(19,15),(61,95,126),shapes):
  name,vx,vy,xoff,halfheight=shape;other=t.Q if actor==t.P else t.P;mode=1 if(actor==t.P)==(height==19)else 3;c.word(0xFF84,mode);c.byte(0xF516,0)
  n.spring();n.actor(other,2000,600);n.actor(actor,1000+xoff,800-halfheight-height+1,0,256,airborne=True);c.byte(actor+0x1E,height);c.byte(actor+0x2C,int(height==15))
  # Nonlaunch top / low diagonal face must genuinely establish source ownership.
  result=n.call('Spring2_Actor',a1=actor,d2=vx,d3=vy)
  assert result==n.last_regs and not(n.sr&1)
  bit=8 if actor==t.P else 16
  assert c.byte(t.O+0x2A)&bit and c.byte(actor+0x2A)&8 and c.byte(actor+0x41)==60,(name,'Initial spring ride',actor,height)
  # A valid owner keeps the original S2 riding behavior, including its
  # walking-height snap, rather than being discarded by the mismatch guard.
  result=n.call('Spring2_Actor',a1=actor,d2=vx,d3=vy)
  assert result==n.last_regs and not(n.sr&1)
  assert c.byte(t.O+0x2A)&bit and c.byte(actor+0x2A)&8 and c.byte(actor+0x41)==60,(name,'Valid spring owner lost',actor,height)
  expected_y=800-(15 if not vy else 16)-height
  assert c.word(actor+0x14)==expected_y,(name,'Source valid-rider height changed',actor,height,c.word(actor+0x14),expected_y)
  valid+=1
  platform=t.P+owner*74;n.blank(platform);n.long(platform,lookup('TTZ_Return'));c.byte(platform+5,2);c.byte(platform+4,0x84);c.byte(platform+7,32);c.word(platform+0x10,1000);c.word(platform+0x14,700)
  # Place the rider onto the adjacent platform's actual landing face. Only
  # SolidObject may change the standing identity; no ownership bytes are set.
  c.word(actor+0x14,700-16-height+1);c.word(actor+0x1A,0)
  n.call('SpringOwnership_Legacy',a0=platform,a1=actor)
  assert c.byte(actor+0x41)==owner and c.byte(actor+0x2A)&8,(name,'Legacy transfer failed',actor,height,owner)
  stale_before=bool(c.byte(t.O+0x2A)&bit)
  assert stale_before==(actor==t.Q),(name,'Actual engine partner standing format',actor,stale_before)
  stale+=stale_before
  snapshots=[n.snapshot(a)for a in(actor,other,platform)]
  for _ in range(2):
   result=n.call('Spring2_Actor',a1=actor,d2=vx,d3=vy)
   assert result==n.last_regs and not(n.sr&1)
   assert [n.snapshot(a)for a in(actor,other,platform)]==snapshots,(name,'Old spring stole new platform rider',actor,height,owner,c.word(actor+0x14))
   assert not c.byte(t.O+0x2A)&bit,(name,'Stale spring standing bit survived',actor)
  cases+=1
 assert n.path.read_bytes()==n.image
 report=dict(region=region,rom_path=str(n.path),rom_sha256=hashlib.sha256(n.image).hexdigest(),actual_native_transfer_cases=cases,valid_existing_owner_source_rides=valid,confirmed_legacy_partner_stale_bits_released=stale,actual_legacy_solid_used=True,both_actor_slots_and_both_character_radii=True,all_five_nonlaunch_faces=True,three_new_platform_slot_identities=[61,95,126],actor_other_actor_and_new_platform_all74bytes_unchanged_after_release=True,all15_registers_preserved=True)
 (ROOT/f'32x/generated/test-spring2-ownership-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:scenario(sys.argv[1]if len(sys.argv)>1 else'auto');os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
