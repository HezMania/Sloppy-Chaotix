"""Actual68000 VBlank-credit reservation/acceptance and both-port input proof.

No speed conclusion: CPU mailbox isolates helper contracts; real IRQ supplies
clock/input while Wait runs. No state save/load is used.
"""
import hashlib,itertools,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c;lookup=f.address
 def lng(a):return c.word(a)<<16|c.word(a+2)
 def setlong(a,v):n.long(a,v&0xffffffff)
 stem=R/f'TEMPfolder/credit-wait-{os.getpid()}'
 stem.with_suffix('.asm').write_text(f''' org $FFFFA700
 jsr (${lookup('BPN_WaitUpdateCredit'):X}).l
 move.w sr,($FFFFA3F0).w
 move.w #$2700,sr
 rts
''')
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not p.returncode,p.stdout+p.stderr
 for i,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa700+i,b)
 f.address=lambda name:0xffffa700 if name=='WaitStub'else lookup(name)
 scenes=tuple(range(1,8)) if os.environ.get("BOSS_MAIN_ALL7")=="1" else (3,5,7)
 cases=0
 for gm,owner,mode,enabled,enc,debug,pause in itertools.product((0,12),(0,0x4250),(0,2),(0,1),range(9),(0,1),(0,1)):
  c.byte(0xf600,gm);c.word(0xf5aa,owner);c.word(0x7b82,mode);c.byte(0x7d79,enabled);c.byte(0xff8d,enc);c.word(0xfe08,debug);c.word(lookup('f_pause')&65535,pause)
  regs=n.call('BPN_MainCaptureEnabled');wanted=gm==12 and owner==0x4250 and mode==2 and enabled==1 and enc in scenes and not debug and not pause
  assert bool(n.sr&4)==wanted and regs==n.last_regs,('EnabledGPR/Z',gm,owner,mode,enabled,enc,debug,pause)
  cases+=1
 def valid():
  c.byte(0xf600,12);c.word(0xf5aa,0x4250);c.word(0x7b82,2);c.word(0x7b80,2);c.word(0x7bae,1);c.byte(0x7d79,1);c.byte(0x7d78,0);c.byte(0xff8d,3);c.word(0xfe08,0);c.word(lookup('f_pause')&65535,0);c.word(0x7bce,0);c.word(0x7bac,0)
 cold_cases=0
 for enc in range(9):
  c.byte(0xff8d,enc);c.word(0xf5aa,0);c.word(0x7d78,0xa501);c.word(0xf5ac,0)
  for i in range(24):c.byte(0x7d20+i,0xa5)
  n.call('BPN_ColdEntry')
  if 1<=enc<=7:assert c.word(0x7d78)==0 and not any(c.byte(0x7d20+i)for i in range(24)),('Freshsceneleftstalecredits/flags',enc)
  else:assert c.word(0x7d78)==0xa501 and all(c.byte(0x7d20+i)==0xa5 for i in range(24)),('OrdinaryscenecreditRAMwrite',enc)
  cold_cases+=1
 valid();n.call('BPN_Initialize');epoch=c.word(0x7b84);valid();setlong(0x7b92,0);setlong(0x7bf0,0)
 frame=c.word(0xfe04);start=lng(0xfe0c);regs=n.call('WaitStub');assert regs==n.last_regs
 assert lng(0xfe0c)!=start and lng(0x7d20)==lng(0x7d28)==lng(0x7d32) and c.word(0x7d24)==1 and lng(0x7d2c)==0 and c.word(0xfe04)==frame,'Init must wait earnedIRQ without advancing gameplay'
 assert c.word(0xa3f0)&0x700==0x300,'Wait must enable original IRQmask'
 # Backpressure owns the reservation but cannot consume it or freeze input.
 for a in(0x3c00,0x4e00):c.word(a,0x18);c.word(a+2,epoch)
 before=bytes(c.byte(0x7d20+i)for i in range(24));c.word(0x7bd8,0);regs=n.call('BPN_BeginUpdate')
 assert regs[0]==0xffffffff and bytes(c.byte(0x7d20+i)for i in range(24))==before and not c.word(0x7bd8),'BlockedBeginchargedcredit/input'
 # Real successfulBegin consumes exactlyonce; no free-standing Accept onfailure.
 c.word(0x3c00,0);c.word(0x4e00,0);used=lng(0x7d2c);consumed=lng(0x7d20);regs=n.call('BPN_BeginUpdate')
 assert regs[0]==0 and lng(0x7d2c)==used+1 and lng(0x7d20)==consumed+1 and not c.word(0x7d24) and c.word(0x7bd8)==1,'SuccessfulBegin mustchargeoneearnedcredit'
 last=lng(0x7d32);regs=n.call('BPN_AcceptUpdateCredit');assert regs==n.last_regs and lng(0x7d2c)==used+1 and lng(0x7d32)==last,'Duplicatecharge'
 # Even with backlog, a second reservation waits the next actual IRQinterval.
 now=lng(0xfe0c);setlong(0x7d20,now-10);setlong(0x7d32,now);before_used=lng(0x7d2c);n.call('WaitStub');assert lng(0xfe0c)!=now and lng(0x7d2c)==before_used and c.word(0x7d24)==1,'BacklogburstwithinoneIRQ'
 n.call('BPN_AcceptUpdateCredit');assert lng(0x7d20)==(now-9)&0xffffffff and lng(0x7d2c)==before_used+1,'Droppedbacklog'
 # Modular32-bit physical sequence wraps without synthesizing/droppingcredits.
 setlong(0xfe0c,0);setlong(0x7d20,0xffffffff);setlong(0x7d32,0xffffffff);c.word(0x7d24,1);before_used=lng(0x7d2c);n.call('BPN_AcceptUpdateCredit');assert lng(0x7d20)==0 and lng(0x7d32)==0 and lng(0x7d2c)==before_used+1,'32bitwrap'
 # Oldbuilding frame at opt-in lacks reservation and mustnot becharged.
 c.word(0x7d24,0);setlong(0xfe0c,100);setlong(0x7d20,90);setlong(0x7d32,99);used=lng(0x7d2c);n.call('BPN_AcceptUpdateCredit');assert lng(0x7d20)==90 and lng(0x7d2c)==used,'Unreservedhandoffcharged'
 c.word(0x7d24,1);c.word(0x7d26,(epoch+1)&65535);n.call('BPN_AcceptUpdateCredit');assert lng(0x7d20)==90 and lng(0x7d2c)==used,'Staleepochcharged'
 n.call('BPN_ResetUpdateCredits');assert not any(c.byte(0x7d20+i)for i in range(24)) and c.byte(0x7d79)==1,'Resetownership/lifecycle'
 # PhysicalIRQ captures bothports while a current update owns its liveinputs.
 c.buttons={0,1,8};c.buttons2={0,1,8};c.run(2);c.word(0xf604,0x1234);c.word(0xf606,0x5678);c.word(0x7bd8,1);c.word(0x7bd6,0);n.call('WaitStub')
 assert (c.word(0xf604),c.word(0xf606))==(0x1234,0x5678),'IRQoverwroteownedinputs'
 assert c.byte(0x7bd6)&0x70==0x70 and c.byte(0x7bd7)&0x70==0x70,'Physicalbothportspresslost'
 n.call('BPN_InputBegin');assert c.byte(0xf605)&0x70==0x70 and c.byte(0xf607)&0x70==0x70,'Snapshotlostpress'
 n.call('BPN_InputBegin');assert not c.byte(0xf605)&0x70 and not c.byte(0xf607)&0x70,'Actionedgereplayed'
 c.buttons.clear();c.buttons2.clear();c.run(2);setlong(0x7d32,lng(0xfe0c));n.call('WaitStub');n.call('BPN_InputEnd');assert not c.byte(0xf604)&0x70 and not c.byte(0xf606)&0x70,'Physicalreleasewithheld'
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),predicate_cases=cases,expected_enabled_encounters=scenes,fresh_scene_flag_credit_clear_cases=cold_cases,predicate_allGPRs=True,actual_IRQ_credit_wait=True,blocked_Begin_no_charge=True,successful_Begin_one_charge=True,LastStart_prevents_burst=True,retained_backlog=True,wrap32=True,unreserved_stale_epoch_and_duplicate_rejected=True,reset_preserves_enable=True,both_ports_physical_edges_once_and_live_snapshot_owned=True,no_state_save_load=True,wait_and_blocked_no_gameplay_timer_advance=True,performance_not_established=True)
 (R/'32x/generated/test-boss-update-credits.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)

