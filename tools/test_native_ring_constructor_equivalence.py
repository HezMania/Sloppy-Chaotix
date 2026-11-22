"""Actual ROM RingLoss constructor/lifecycle differential with bounded pool canaries."""
import hashlib,itertools,json,os,random,struct,subprocess,sys,traceback,zipfile
from pathlib import Path
import test_mm_32x as t
ROOT=t.ROOT;P=0xd000;FIRST=0xd940;END=0xf500

def case_rows():
 cases=[]
 for count,source,pattern in itertools.product((0,1,2,31,32,33,99,65535),(0,31,63,64,94,95),('empty','full','alternating','low64','high32','last2free','only63free','only64free','only95free','random')):
  cases.append(dict(kind='constructor',count=count,source=source,pattern=pattern,steps=1,routine=0,col=0))
 for routine,col,steps,vx,vy in itertools.product((2,4,6,8),(0,),(1,2,6,24),(-0x200,0,0x200),(-0x300,0,0x300)):
  cases.append(dict(kind='lifecycle',count=99,source=42,pattern='full',steps=steps,routine=routine,col=0x47 if routine==2 else 0,vx=vx,vy=vy))
 return cases

def main(mode='compare',region='auto'):
 path=t.ROM.resolve();image=path.read_bytes();archive=ROOT/f'TEMPfolder/native-ring-baseline66-{region}.zip';rng=random.Random(0x7266)
 asm=f""" org $7F000
 move.w #$2700,sr
wait:
 move.w ($FFFFA3D0).w,d5
 cmp.w ($FFFFA3D2).w,d5
 beq.s wait
 move.w d5,($FFFFA3DA).w
next:
 movea.w ($FFFFA3D4).w,a0
 tst.l (a0)
 beq.s done
 move.w ($FFFFA3D6).w,d7
 movea.l ($FFFFA3DC).w,a5
 jsr (a5)
 move.w d7,($FFFFA3E0).w
 move.l a0,($FFFFA3E2).w
 subq.w #1,($FFFFA3D8).w
 bne.s next
done:
 move.w ($FFFFA3DA).w,($FFFFA3D2).w
 bra.s wait
"""
 stem=ROOT/f'TEMPfolder/native-ring-oracle-{region}-{mode}';stem.with_suffix('.asm').write_text(asm);proc=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not proc.returncode,proc.stdout+proc.stderr
 payload=stem.with_suffix('.bin').read_bytes();assert set(image[0x7f000:0x7f400])=={255};patched=bytearray(image);patched[0x7f000:0x7f000+len(payload)]=payload;struct.pack_into('>H',patched,0x18e,sum(struct.unpack('>'+str((len(patched)-512)//2)+'H',patched[512:]))&65535);diag=stem.with_suffix('.32x');diag.write_bytes(patched);prior=t.ROM;t.ROM=diag;c=t.core(region,1);t.ROM=prior;t.long(c,P,0x7f000);c.run(2)
 ring=t.address('RingLoss');mapping=t.address('Map_Ring');idle=t.address('TTZ_Return');pointer_ids={ring:0x100001,mapping:0x100002,idle:0x100003}
 z=zipfile.ZipFile(archive,'w'if mode=='baseline'else'r',compression=zipfile.ZIP_DEFLATED);old=None if mode=='baseline'else json.loads(z.read('manifest.json'));checks=[]
 try:
  for index,case in enumerate(case_rows()):
   # Occupied records are preserved; free records have independent fractions.
   before=[];available=[]
   for slot in range(128):
    record=bytearray(74);dynamic=slot-32;occupied=True
    if dynamic>=0:
     pattern=case['pattern'];occupied=(pattern=='full'or(pattern=='alternating'and dynamic%2==0)or(pattern=='low64'and dynamic<64)or(pattern=='high32'and dynamic>=64)or(pattern=='last2free'and dynamic<94)or(pattern.startswith('only')and dynamic!=int(pattern[4:-4]))or(pattern=='random'and rng.randrange(5)!=0))
     if dynamic==case['source']:occupied=True
    if occupied:
     record[:4]=struct.pack('>I',idle)
     for off in range(4,74):record[off]=rng.randrange(256)
    record[18:20]=struct.pack('>H',rng.randrange(65536));record[22:24]=struct.pack('>H',rng.randrange(65536))
    if dynamic>=0 and not occupied:available.append(dynamic)
    for off,value in enumerate(record):c.byte(P+slot*74+off,value)
    before.append(bytes(record))
   a0=FIRST+case['source']*74;t.long(c,a0,ring);c.byte(a0+5,case['routine']);c.byte(a0+0x28,case['col']);c.word(a0+16,1000);c.word(a0+20,1500)
   if case['kind']=='lifecycle':
    for off in range(4,74):c.byte(a0+off,0)
    c.byte(a0+4,0x44);c.byte(a0+5,case['routine']);c.byte(a0+7,8);c.word(a0+8,0x180);t.long(c,a0+12,mapping);c.word(a0+16,1000);c.word(a0+18,0xabcd);c.word(a0+20,1500);c.word(a0+22,0x4321);c.byte(a0+0x28,case['col']);c.byte(a0+0x1e,8);c.byte(a0+0x1f,8);c.word(a0+0x18,case['vx']&65535);c.word(a0+0x1a,case['vy']&65535);t.long(c,a0+0x30,(case['vx']<<8)&0xffffffff);c.byte(a0+0x20,1)
   source_fractions=(c.word(a0+18),c.word(a0+22))
   for a in range(0xc800,0xcb00):c.byte(a,0xa5)
   for a in range(0xcfd0,0xcfd8):c.byte(a,0)
   for a in range(0xcff0,0xd000):c.byte(a,0x6d)
   for a in range(0xf500,0xf540):c.byte(a,0x7b)
   c.word(0xfe20,case['count']);c.byte(0xfe1b,0);c.byte(0xfe1c,0);c.byte(0xfe1d,0);c.byte(0xfe12,3);c.byte(0xfec6,255);c.byte(0xfec7,2);c.word(0xf72e,0x1fff);c.word(0xf700,840);c.word(0xf704,1388);c.word(0xf590,0);c.word(0xf594,0);c.word(0xf596,0);c.byte(0xfe05,0)
   c.word(0xa3d4,a0);c.word(0xa3d6,1);c.word(0xa3d8,case['steps']);t.long(c,0xa3dc,ring);token=(c.word(0xa3d0)+1)&65535;c.word(0xa3d0,token)
   for _ in range(4):
    c.run(1)
    if c.word(0xa3d2)==token:break
   assert c.word(0xa3d2)==token,('Ring native callback stalled',case)
   records=[bytes(c.byte(P+slot*74+off)for off in range(74))for slot in range(128)]
   assert all(c.byte(a)==0x6d for a in range(0xcff0,0xd000))and all(c.byte(a)==0x7b for a in range(0xf500,0xf540)),('Pool bounds overrun',case)
   if case['kind']=='constructor':
    wanted=1+len(available)if case['count']==0 else min(min(case['count'],32),1+len(available));order=[case['source']]+available[:wanted-1]
    actual=[i for i in range(96)if struct.unpack_from('>I',records[32+i])[0]==ring];assert set(actual)==set(order),('Allocation order/count',case,actual,order)
    velocities=t.address('RLoss_LaunchVelocities')
    for launch,slot in enumerate(order):
     vx,vy=struct.unpack_from('>hh',image,velocities+launch*4);record=records[32+slot]
     assert struct.unpack_from('>h',record,0x18)[0]==vx and struct.unpack_from('>h',record,0x1a)[0]==vy+(0x18 if launch==0 else 0),('Velocity/order changed',case,slot,launch)
     if launch:
      assert record[18:20]==before[32+slot][18:20]and record[22:24]==before[32+slot][22:24],('Free-slot fraction overwritten',case,slot)
     else:
      assert struct.unpack_from('>I',record,16)[0]==(((1000<<16)|source_fractions[0])+vx*256)&0xffffffff
      assert struct.unpack_from('>I',record,20)[0]==(((1500<<16)|source_fractions[1])+vy*256)&0xffffffff
    assert c.word(0xfe20)==0
   canonical=bytearray()
   for record in records:
    record=bytearray(record)
    for off in(0,12):
     value=struct.unpack_from('>I',record,off)[0]
     if value in pointer_ids:struct.pack_into('>I',record,off,pointer_ids[value])
    canonical.extend(record)
   canonical+=bytes(c.byte(a)for a in range(0xc800,0xcb00))+bytes(c.byte(a)for a in range(0xcfd0,0xcfd8))+bytes(c.byte(a)for a in range(0xf590,0xf598))+bytes(c.byte(a)for a in range(0xfe12,0xfe30))+bytes(c.byte(a)for a in range(0xfec6,0xfeca))
   assert c.word(0xa3e0)==1 and c.word(0xa3e4)==a0,('A0/D7 caller contract changed',case)
   key=f'{index}.bin'
   if mode=='baseline':z.writestr(key,canonical)
   else:
    expected=z.read(key);assert bytes(canonical)==expected,('Native RingLoss differs',index,case,[(i,a,b)for i,(a,b)in enumerate(zip(canonical,expected))if a!=b][:24])
   checks.append(dict(case=index,kind=case['kind'],sha256=hashlib.sha256(canonical).hexdigest()))
   if index%150==0:print('Checked native ring cases',mode,index,flush=True)
  report=dict(mode=mode,region=region,rom_path=str(path),rom_sha256=hashlib.sha256(image).hexdigest(),native_cases=len(checks),counts=[0,1,2,31,32,33,99,65535],all_pool_start_end_patterns=True,zero_count_bounded_fullpool=True,ascending_slot_velocity_order=True,fraction_positions_preserved=True,full_object_records_and_queue_dirty_equal=True,caller_a0_d7_preserved=True,steps=[1,2,6,24],results=checks)
  if mode=='baseline':z.writestr('manifest.json',json.dumps(report))
  else:
   report['baseline_sha256']=old['rom_sha256'];(t.OUT/f'test-native-ring-constructor-equivalence-{region}.json').write_text(json.dumps(report,indent=2)+'\n')
  assert path.read_bytes()==image;print('REPORT '+json.dumps({k:v for k,v in report.items()if k!='results'}),flush=True)
 finally:z.close()
if __name__=='__main__':
 try:main(sys.argv[1]if len(sys.argv)>1 else'compare',sys.argv[2]if len(sys.argv)>2 else'auto');os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
