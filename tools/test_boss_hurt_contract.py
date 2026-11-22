"""Actual CPU CB_Hurt contract against its pre-optimization adapter.

Freeze only after the call, compare all native RAM except caller stack and the
explicit oracle selector; pending proxy commits and real hurt side effects stay.
"""
import ctypes as C,hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_egg_barrier as t
R=t.ROOT

def main():
 out=R/'TEMPfolder/boss-hurt-contract';out.mkdir(exist_ok=True)
 addr=t.addr
 asm=f''' include "Constants.asm"
 include "Variables.asm"
 org $95000
Hook:
 move.w #$2700,sr
 movem.l Canaries(pc),d0-d7/a0-a6
 movea.w ($FFFFF5CC).w,a0
 tst.b ($FFFFF5CA).w
 beq.s Old
 move.w #$2700,sr
 jsr (${addr('CB_Hurt'):X}).l
 bra.s Save
Old:
 move.w #$2700,sr
 bsr.w OldHurt
Save:
 movem.l d0-d7/a0-a6,($FFFFA300).w
 move.w sr,($FFFFA33C).w
 move.w #1,($FFFFA33E).w
Stopped: bra.s Stopped
Canaries:
 dc.l $10203040,$11213141,$12223242,$13233343
 dc.l $14243444,$15253545,$16263646,$17273747
 dc.l $FFFFA280,$FFFFC380,$FFFFC390,$FFFFC3A0
 dc.l $FFFFC3B0,$FFFFC3C0,$FFFFD948
OldHurt:
 movem.l d0-d7/a0-a6,-(sp)
 jsr (${addr('CB_CommitPlayers'):X}).l
 jsr (${addr('CB_ProxyToNative'):X}).l
 movea.l a0,a3
 movea.l a1,a0
 tst.l (a0)
 beq.s Done
 cmpi.b #4,obRoutine(a0)
 bhs.s Done
 tst.w flashtime(a0)
 bne.s Done
 tst.b (v_invinc).w
 bne.s Done
 lea -8(a6),a2
 jsr (${addr('HurtSonic'):X}).l
 movea.l a0,a1
 movea.l a3,a0
 jsr (${addr('CB_SyncOne'):X}).l
 jsr (${addr('CB_SyncPlayers'):X}).l
Done:
 movem.l (sp)+,d0-d7/a0-a6
 rts
'''
 (out/'hook.asm').write_text(asm)
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',f'{out}/hook.asm,{out}/hook.bin'],capture_output=True)
 assert not p.returncode,p.stdout+p.stderr
 rom=bytearray(t.ROM.read_bytes());code=(out/'hook.bin').read_bytes()
 assert rom[0x95000:0x95c00]==b'\xff'*0xc00
 rom[0x95000:0x95000+len(code)]=code
 struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
 t.em.test_rom=lambda:bytes(rom)
 c=t.em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 c.byte(0xff8d,4);c.word(0xfe10,0x404);c.word(0xfe02,1)
 settled=0
 for _ in range(1200):
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
  settled=settled+1 if c.byte(0xf600)==12 and c.byte(0xd005)==2 else 0
  if settled==4:break
 assert settled==4
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size()
 buffer=C.create_string_buffer(size);assert c.dll.retro_serialize(buffer,size);initial=buffer.raw
 c.dll.retro_unserialize.argtypes=[C.c_void_p,C.c_size_t];c.dll.retro_unserialize.restype=C.c_bool
 rows=[]
 variants=[('absent',0,2,0,0,64),('hurt',1,4,0,0,64),('dying',1,6,0,0,64),('flash',1,2,120,0,64),('invincible',1,2,0,1,64),('damage',1,2,0,0,64),('zero_rings',1,2,0,0,0)]
 for target in(0,1):
  for name,active,routine,flash,invinc,rings in variants:
   snapshots=[]
   for new in(0,1):
    assert c.dll.retro_unserialize(C.create_string_buffer(initial),size)
    for a in range(0xd940,0xf500,74):
     for i in range(74):c.byte(a+i,0)
    for i in range(64):c.byte(0xa300+i,0)
    for i,native in enumerate((0xd000,0xd4a0)):
     proxy=0xa280+i*64
     t.lng(c,native,0x95000 if i==0 else addr('TailsFollowerCore'))
     c.byte(native+5,routine if i==target else 2);c.word(native+0x34,flash if i==target else 0)
     c.byte(native+0x33,0);c.word(native+0x10,0xe00+i*20);c.word(native+0x14,0x240)
     t.lng(c,proxy+8,((0xe80+i*32)<<16)|0x1234);t.lng(c,proxy+12,(0x230<<16)|0x5678)
     t.lng(c,proxy+0x18,0x123400);t.lng(c,proxy+0x1c,0xfffe1200)
     c.byte(proxy+7,0xe);c.byte(proxy+0x25,1)
    t.lng(c,0xd940,0 if not active else addr('TTZ_Return'));c.word(0xd950,0xe40);c.word(0xd954,0x230)
    # The oracle hook is on the primary callback; test absence is simulated
    # with its first long cleared immediately before the actual function.
    # A native test attacker is separate from the player being selected.
    if not active:
     if target==1:t.lng(c,0xd4a0,0)
     else:
      # Hook executes in slot32 so the selected primary can genuinely be absent.
      t.lng(c,0xd000,0);t.lng(c,0xd940,0x95000)
    c.byte(0xfe2d,invinc);c.word(0xfe20,rings);c.byte(0xfe12,0)
    c.word(0xf5cc,0xa280+target*64);c.byte(0xf5ca,new)
    c.run(2)
    assert c.word(0xa33e)==1,('Hook',target,name,new,c.byte(0xf600))
    chunks=t.state_chunks(c);ram=bytearray(t.swapped(chunks[2]));ram[0xf5ca]=0
    ram[0xfc00:0xfe00]=bytes(512)
    snapshots.append(bytes(ram))
   bad=[i for i,(a,b)in enumerate(zip(*snapshots))if a!=b]
   remaining_rings=struct.unpack_from('>H',snapshots[1],0xfe20)[0]
   native=0xd000+target*0x4a0
   resulting_routines=[snapshots[1][a+5]for a in(0xd000,0xd4a0)]
   row=dict(target=target,case=name,passed=not bad,remaining_rings=remaining_rings,native_routines=resulting_routines,first_differences=[hex(i)for i in bad[:12]])
   ring_actors=sum(struct.unpack_from('>I',snapshots[1],a)[0]==addr('RingLoss')for a in range(0xd000,0xf500,74))
   row['new_ring_loss_objects']=ring_actors
   if name=='damage':assert resulting_routines[target]==4 and (target==1 or ring_actors>0),('Expected actual hurt',row)
   if name in('flash','invincible'):
    expected_x=((0xe80+target*32)<<16)|0x1234
    assert struct.unpack_from('>I',snapshots[1],native+0x10)[0]==expected_x,('Pending position',row)
   rows.append(row);print(row,flush=True)
   assert not bad,row
 report=dict(rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),cases=len(rows),pending_proxy_commits=True,all_registers_and_CCR=True,actual_ring_loss_and_death=True,rows=rows,passed=all(x['passed']for x in rows))
 (R/'32x/generated/test-boss-hurt-contract.json').write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
