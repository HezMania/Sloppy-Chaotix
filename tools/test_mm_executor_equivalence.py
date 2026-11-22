"""Actual29/31 native executor bytes: ordering,D7,128normal/32frozen,mutation."""
import hashlib,json,os,random,re,struct,subprocess,sys,traceback
from pathlib import Path
import test_mm_32x as t
ROOT=Path(__file__).resolve().parents[1]

def scenario(region='auto'):
 path=t.ROM.resolve();image=path.read_bytes();oldpath=ROOT/'TEMPfolder/mm-hud29.32x';oldimage=oldpath.read_bytes();oldlist=ROOT/'TEMPfolder/mm-hud29.lst'
 def addr(path,name):
  m=re.search(r'^([0-9A-F]{8})[^\n]*\b'+name+':',path.read_text(),re.M);assert m,name;return int(m[1],16)
 clones=[];locations=(0x7f300,0x7f500)
 for rom,listing,location in((oldimage,oldlist,locations[0]),(image,t.LIST,locations[1])):
  a=addr(listing,'ExecuteObjects');z=addr(listing,'SetObjectID');body=bytearray(rom[a:z]);section=listing.read_text();i=section.index('ExecuteObjects:');section=section[i:section.index('; End of function ExecuteObjects',i)]
  calls=re.findall(r'^([0-9A-F]{8})[^\n]*bsr\.w\s+DisplaySprite',section,re.M);assert len(calls)==1
  offset=int(calls[0],16)-a;assert body[offset:offset+2]==b'\x61\x00';struct.pack_into('>h',body,offset+2,0x7f200-(location+offset+2));clones.append((location,body))
 asm=f''' org $7F000
 cmpi.w #$BEEF,($FFFFA3D0).w
 beq.s enter
 jmp ($7F500).l
enter:
 move.w #$2700,sr
wait:
 move.w ($FFFFA3D2).w,d5
 cmp.w ($FFFFA3D4).w,d5
 beq.s wait
 move.w d5,($FFFFA3D4).w
 clr.w ($FFFFA3E0).w
 movea.l ($FFFFA3D8).w,a5
 jsr (a5)
 move.w d7,($FFFFA3E2).w
 move.l a0,($FFFFA3E4).w
 move.w ($FFFFA3D4).w,($FFFFA3D6).w
 bra.s wait
 org $7F100
Callback:
 moveq #0,d2
 bsr.w Log
 addq.w #1,$32(a0)
 moveq #0,d0
 move.b $2D(a0),d0
 cmpi.w #1,d0
 beq.s selfDelete
 cmpi.w #2,d0
 beq.s allocate
 cmpi.w #3,d0
 beq.s deleteTarget
 cmpi.w #4,d0
 beq.s spawnTarget
 cmpi.w #5,d0
 beq.s freeze
 cmpi.w #6,d0
 beq.s thaw
 cmpi.w #7,d0
 beq.s visibility
 rts
selfDelete:clr.l (a0)
 rts
allocate:
 jsr (${t.address('FindFreeObj'):X}).l
 bne.s done
 bra.s spawn
getTarget:
 moveq #0,d0
 move.w $30(a0),d0
 mulu.w #74,d0
 lea ($FFFFD000).w,a1
 adda.w d0,a1
 rts
deleteTarget:
 bsr.s getTarget
 clr.l (a1)
 rts
spawnTarget:
 bsr.s getTarget
 tst.l (a1)
 bne.s done
spawn:
 move.l #Callback,(a1)
 clr.b $2D(a1)
 move.b #$A5,$2C(a1)
 rts
freeze:move.b #6,($FFFFD005).w
 rts
thaw:move.b #2,($FFFFD005).w
 rts
visibility:
 bsr.s getTarget
 eori.b #$80,4(a1)
done:rts
 org $7F200
DisplayRecorder:
 moveq #1,d2
 bsr.s Log
 rts
Log:
 movem.l d0-d2/a1,-(sp)
 moveq #0,d1
 move.w ($FFFFA3E0).w,d1
 mulu.w #6,d1
 lea ($FFFFB000).w,a1
 adda.w d1,a1
 move.l a0,d0
 subi.l #$FFFFD000,d0
 divu.w #74,d0
 move.w d0,(a1)
 move.w d7,2(a1)
 move.w d2,4(a1)
 addq.w #1,($FFFFA3E0).w
 movem.l (sp)+,d0-d2/a1
 rts
'''
 stem=ROOT/f'TEMPfolder/mm-executor-oracle-{region}';stem.with_suffix('.asm').write_text(asm);p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not p.returncode,p.stdout+p.stderr
 b=bytearray(image);payload=stem.with_suffix('.bin').read_bytes();assert set(b[0x7f000:0x7f600])=={255};b[0x7f000:0x7f000+len(payload)]=payload
 for at,body in clones:b[at:at+len(body)]=body
 struct.pack_into('>HI',b,t.address('ExecuteObjects'),0x4ef9,0x7f000);struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);diag=stem.with_suffix('.32x');diag.write_bytes(b);old=t.ROM;t.ROM=diag;c=t.core(region,1,0,2);t.ROM=old;c.word(0xa3d0,0xbeef);c.run(2)
 rng=random.Random(0x455845);cases=[]
 for frozen in(False,True):
  for shape in('all','none','first','last','boundaries','allocate-future','allocate-past','delete-future','spawn-next','mode-change','visibility','random'):
   repeats=64 if shape=='random'else 1
   for _ in range(repeats):
    slots=bytearray(128*74)
    for i in range(128):
     a=i*74;alive=shape not in('none','first','last','boundaries')
     if shape=='random':alive=rng.randrange(4)!=0
     if shape=='first':alive=i==0
     if shape=='last':alive=i==127
     if shape=='boundaries':alive=i in(0,3,4,31,32,63,64,95,96,123,124,127)
     if shape=='allocate-future':alive=i!=100
     if shape=='allocate-past':alive=i!=33
     if shape=='spawn-next':alive=i%2==0
     if alive:struct.pack_into('>I',slots,a,0x7f100)
     slots[a+4]=rng.choice((4,0x84));slots[a+5]=2;slots[a+0x2c]=i;slots[a+0x2d]=rng.randrange(8)if shape=='random'else 0;struct.pack_into('>H',slots,a+0x30,rng.randrange(128))
     if shape in('allocate-future','allocate-past')and i==64:slots[a+0x2d]=2
     if shape=='delete-future':slots[a+0x2d]=3;struct.pack_into('>H',slots,a+0x30,min(127,i+1))
     if shape=='spawn-next':slots[a+0x2d]=4;struct.pack_into('>H',slots,a+0x30,min(127,i+1))
     if shape=='mode-change'and i==0:slots[a+0x2d]=6 if frozen else 5
     if shape=='visibility'and i<32:slots[a+0x2d]=7;struct.pack_into('>H',slots,a+0x30,i+32)
    slots[5]=6 if frozen else 2;cases.append((frozen,shape,rng.choice((0,2,5)),slots))
 def run(location,case):
  frozen,shape,zone,slots=case
  for i,v in enumerate(slots):c.byte(0xd000+i,v)
  c.byte(0xfe10,zone);c.byte(0xf566,0xab)
  for a in(0xf590,0xf596,0xf598):c.word(a,0x9876)
  t.long(c,0xa3d8,location);token=(c.word(0xa3d2)+1)&65535;c.word(0xa3d2,token)
  for _ in range(4):
   c.run(1)
   if c.word(0xa3d6)==token:break
  assert c.word(0xa3d6)==token
  assert c.word(0xa3e2)==0xffff and (c.word(0xa3e4)<<16|c.word(0xa3e6))==0xfffff500
  count=c.word(0xa3e0);assert count<=128
  log=[tuple(c.word(0xb000+i*6+j)for j in(0,2,4))for i in range(count)]
  assert [i for i,d,e in log]==sorted(i for i,d,e in log),(shape,log)
  for i,d7,event in log:assert d7==(31-i if frozen and event==0 else 127-i),(frozen,shape,i,d7,event)
  return bytes(c.byte(0xd000+i)for i in range(128*74)),log,tuple(c.word(a)for a in(0xf590,0xf596,0xf598)),c.byte(0xf566)
 for n,case in enumerate(cases):
  old=run(locations[0],case);new=run(locations[1],case);assert old==new,('Executor divergence',n,case[:3]);
 assert path.read_bytes()==image and oldpath.read_bytes()==oldimage
 report=dict(region=region,rom_path=str(path),rom_sha256=hashlib.sha256(image).hexdigest(),baseline_rom_path=str(oldpath),baseline_rom_sha256=hashlib.sha256(oldimage).hexdigest(),native_cases=len(cases),normal_slots=128,frozen_callbacks=32,frozen_display_slots=96,all_callback_d7_exact=True,callback_order=True,deletion_allocation_future_previous=True,header_flags=True,full_object_state_identical=True,display_stub='Both exact machine-code clones change only the external DisplaySprite displacement to the same ABI-preserving order/D7 logger',incoming_x_note='SUBQ changes X; all native X consumers establish X explicitly before use')
 (ROOT/f'32x/generated/test-mm-executor-equivalence-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:scenario(sys.argv[1]if len(sys.argv)>1 else'auto');os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
