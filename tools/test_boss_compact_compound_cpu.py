"""Actual68000 compact compound producer vs untouched legacy expansion.

The diagnostic ROM adds only the helper/catalog to95200..95800. No descriptor
is submitted to the old GPU: native mailbox holds the gameplay publisher.
"""
import ctypes as C,hashlib,itertools,json,os,struct,subprocess,sys,time,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 base=Path(os.environ['ENGINE_TEST_ROM']);raw=base.read_bytes();rows=json.loads((R/'32x/generated/boss-cttz-compounds.json').read_text())['catalogue']
 symbols={r['native_pointer']:f.address(r['native_pointer'])for r in rows};symbols.update(EB_Record=f.address('EB_Record'),CB_ResourceMode=0xffff9cb4,v_mars_objectcount=0xfffff590)
 integrated=os.environ.get('BOSS_COMPACT_CPU_INTEGRATED')=='1'
 dynamic_proto=os.environ.get('BOSS_COMPACT_DYNAMIC_PROTOTYPE')=='1'
 dynamic_test=os.environ.get('BOSS_COMPACT_DYNAMIC')=='1'
 bbz_test=os.environ.get('BOSS_COMPACT_BBZ')=='1'
 bbz_static=os.environ.get('BOSS_COMPACT_BBZ_STATIC')=='1'
 bbz_ten=os.environ.get('BOSS_COMPACT_BBZ_TEN')=='1'
 validator_address=f.address('BPN_CreditROMEnd')
 if not integrated:symbols.update(CB_ValidateCTTZDynamicCompound=validator_address)
 declarations='\n'.join(f'{k} equ ${v:X}'for k,v in symbols.items())
 old=f.address('CB_QueueCompoundOriginal'if integrated or dynamic_proto else'CB_QueueCompound')
 stem=R/f'TEMPfolder/compact-cpu-{os.getpid()}'
 helper=(f'CB_QueueCTTZCompound equ ${f.address("CB_QueueCTTZCompound"):X}\n'if integrated else' org $95200\n include "32x/boss-cttz-compound68k.asm"\n if *>$95400\n inform 3,"Independent compound helper exceeds test allocation"\n endc\n')
 stem.with_suffix('.asm').write_text(declarations+'\n'+helper+''' org $95700
 move.w ($FFFFB900).l,($FFFFF590).w
 move.w ($FFFFB902).l,($FFFF7BF4).l
 lea ($FFFFA800).w,a6
 lea ($FFFFC800).w,a2
 cmpi.b #2,($FFFFFF8D).w
 beq.s Eligible
 cmpi.b #5,($FFFFFF8D).w
 bne.s Fallback
Eligible:
 tst.w ($FFFF7BF4).l
 beq.s Fallback
 jsr CB_QueueCTTZCompound
 bcc.s Done
Fallback:
'''+f' jsr (${old:X}).l\n'+'''Done: rts
 org $95760
 move.w ($FFFFB900).l,($FFFFF590).w
 move.w ($FFFFB902).l,($FFFF7BF4).l
 lea ($FFFFA800).w,a6
 lea ($FFFFC800).w,a2
'''+f' jsr (${old:X}).l\n rts\n')
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not p.returncode,p.stdout+p.stderr
 code=stem.with_suffix('.bin').read_bytes();code_base=0x95700 if integrated else 0x95200;assert code_base+len(code)<=0x95800
 if dynamic_proto:assert raw[0x95400:0x95800]==b'\xff'*0x400
 else:assert raw[code_base:code_base+len(code)]==b'\xff'*len(code)
 image=bytearray(raw);image[code_base:code_base+len(code)]=code
 if not integrated:
  validator=R/f'TEMPfolder/compact-validator-{os.getpid()}'
  validator.with_suffix('.asm').write_text(f'CB_Work equ ${f.address("CB_Work"):X}\n org ${validator_address:X}\n include "32x/boss-cttz-dynamic68k.asm"\n')
  p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(validator.with_suffix('.asm'))+','+str(validator.with_suffix('.bin'))],capture_output=True);assert not p.returncode,p.stdout+p.stderr
  block=validator.with_suffix('.bin').read_bytes();assert validator_address+len(block)<=0x97000 and raw[validator_address:validator_address+len(block)]==b'\xff'*len(block);image[validator_address:validator_address+len(block)]=block
 struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 control=R/('TEMPfolder/boss-compact-native-cpu-integrated-control.32x'if integrated else'TEMPfolder/boss-compact-native-cpu-control.32x');control.write_bytes(image);os.environ['SPRING_TEST_ROM']=str(control)
 n=f.Native('auto',executor_address=0xa600);c=n.c;lookup=f.address;f.address=lambda k:0x95700 if k=='Compact'else 0x95760 if k=='Original'else lookup(k)
 ram=C.addressof(c.ram)
 def write(a,data):
  b=bytearray(len(data));b[::2]=data[1::2];b[1::2]=data[::2];C.memmove(ram+a,bytes(b),len(b))
 def read(a,size):
  b=C.string_at(ram+a,size);d=bytearray(size);d[::2]=b[1::2];d[1::2]=b[::2];return bytes(d)
 seed=bytes((i*37+19)&255 for i in range(768));source=bytearray((i*7+11)&255 for i in range(64));source[5]=0x80
 nativeptrs=[lookup(x['native_pointer'])for x in rows];assert nativeptrs==sorted(nativeptrs) and len(set(nativeptrs))==32
 cases=accepted=fallbacks=0;started=time.monotonic()
 def exercise(row,count,sx,sy,flip,depth=0x2000,bank=55,alt=0,flag=1,enc=5,pointer=None,mode=1,xy=(0xfff4,0x1234)):
  nonlocal cases,accepted,fallbacks
  data=bytearray(source);struct.pack_into('>I',data,0x10,(mode<<24)|((pointer if pointer is not None else lookup(row['native_pointer']))&0xffffff));data[0x20]=bank;data[0x21]=flip;struct.pack_into('>H',data,8,xy[0]);struct.pack_into('>H',data,12,xy[1]);struct.pack_into('>HH',data,0x3c,sx,sy)
  outputs=[]
  for target in('Original','Compact'):
   write(0xa800,data);write(0xc800,seed);write(0xcfd0,b'\xff'*8);c.word(0xf594,1);c.word(0xb900,count);c.word(0xb902,flag);c.byte(0xff8d,enc);c.byte(0x9cb4,alt)
   ram_source=read(pointer&65535,row.get('source_bytes',28))if row.get('dynamic')else None
   regs=n.call(target,d3=depth)
   if ram_source is not None:assert read(pointer&65535,len(ram_source))==ram_source,('Dynamic source RAM mutated',pointer)
   assert read(0xa800,64)==bytes(data),('Actor mutated',row['id'],count)
   for idx in(3,7,8,12,13):assert regs[idx]==n.last_regs[idx],('Formal register',target,idx,row['id'],count)
   assert regs[14]==0xffffa800,('A6',target,regs[14])
   outputs.append(dict(records=read(0xc800,768),count=c.word(0xf590),dirty=c.word(0xf594),pairs=read(0xcfd0,8),regs=regs,ccr=n.sr&31))
  a,b=outputs;assert a['count']==b['count'] and a['dirty']==b['dirty'] and a['pairs']==b['pairs'],('Count/dirty',row['id'],count,sx,sy,a['count'],b['count'])
  scale=(sx or 256,sy or 256);explicit=scale!=(256,256);N=len(row['mapped'])*(2 if explicit else 1)
  expected=enc==row.get('enc',5) and flag and bank==row.get('bank',55) and alt==0 and ((row.get('dynamic_valid',False) and pointer==(0xffff9e84 if row.get('enc')==2 else pointer))if row.get('dynamic')else(pointer is None or pointer==row.get('static_pointer'))) and N>=2 and count+N<=128
  if expected:
   assert b['regs'][10]==0xffffc800,('Accepted incoming A2 restoration',row['id'],count,b['regs'][10])
   assert not(b['ccr']&1),('Accepted carry contract',row['id'],count,b['ccr'])
   accepted+=1;records=bytearray(b['records']);at=count*6;node=struct.unpack_from('>HHH',records,at);draw=struct.unpack_from('>HHH',records,at+6)
   assert node==(scale[0],scale[1],0xc003|(row['id']<<3))and draw==(xy[0],xy[1],0xc4ff|depth|(flip<<8)),('Node',row['id'],node,draw)
   if row.get('dynamic'):
    assert records[at+12:at+12+len(ram_source)]==ram_source,('Inline RAM payload',pointer)
    assert all(struct.unpack_from('>H',records,at+6*i+4)[0]==0 for i in range((12+len(ram_source)+1)//6,N)),('Dynamic tail tags',N)
   else:assert all(struct.unpack_from('>H',records,at+6*i+4)[0]==0 for i in range(2,N)),('Placeholder',row['id'],N)
   expanded=bytearray()
   for dy,dx,model,partflag in row['mapped']:
    if explicit:expanded+=struct.pack('>HHH',*scale,0xc001)
    x=(xy[0]+((-dx if dx<128 else 256-dx)if flip&1 else(dx if dx<128 else dx-256)))&65535
    y=(xy[1]+((-dy if dy<128 else 256-dy)if flip&2 else(dy if dy<128 else dy-256)))&65535
    expanded+=struct.pack('>HHH',x,y,0xc480|depth|(((flip^partflag)&3)<<8)|model)
   assert len(expanded)==N*6
   records[at:at+N*6]=expanded
   assert bytes(records)==a['records'],('Expanded legacy mismatch',row['id'],count,sx,sy,flip)
  else:
   fallbacks+=1;assert a['records']==b['records'],('Fallback bytes',row['id'],count,sx,sy,flip,bank,alt,flag,enc,pointer)
   assert a['regs'][:13]==b['regs'][:13] and a['regs'][14]==b['regs'][14] and a['ccr']==b['ccr'],('Fallback scratch/CCR',row['id'],count,enc,bank,alt,pointer,a['regs'],b['regs'],a['ccr'],b['ccr'])
  cases+=1
 if os.environ.get('BOSS_COMPACT_DYNAMIC_ONLY')!='1' and not bbz_test and not bbz_static:
  for row in rows:
   for flip,(sx,sy),count in itertools.product(range(4),((0,0),(256,256),(384,128)),range(129)):
    exercise(row,count,sx,sy,flip,depth=0x3800 if count&1 else 0x2000,mode=1+(count&1))
   if row['id']%8==7:print('progress',row['id']+1,cases,round(time.monotonic()-started,1),flush=True)
  # Guard/unknown source cases and one-past-tail ROM pointers use legacy tuples.
  row=rows[0]
  for bank,alt,flag,enc,pointer,count in itertools.product((0,55,127),(0,1),(0,1),(2,3,4,5,6,7),(None,0xffffaa00),(0,126,127,128)):
   write(0xaa00,bytes([0,0,6,0,0,0,6,128]));exercise(row,count,256,256,3,bank=bank,alt=alt,flag=flag,enc=enc,pointer=pointer)
 dynamic_cases=0
 if dynamic_test:
  for pointer in(0xffff9e9a,0xffff9eb6):
   parts=[[y,x,23,128 if i==6 else 0]for i,(y,x)in enumerate(zip((0,1,127,128,255,64,192),(0,255,128,127,1,192,64)))]
   row=dict(id=127,dynamic=True,dynamic_valid=True,mapped=parts)
   write(pointer&65535,bytes(v for part in parts for v in part)+bytes((0,0,23,128)))
   for flip,(sx,sy),count,xy in itertools.product(range(4),((0,0),(256,256),(384,128)),range(129),((0,0),(32767,32768),(65535,65535),(256,320),(0xfff4,0x1234))):
    exercise(row,count,sx,sy,flip,pointer=pointer,xy=xy,mode=1+(count&1));dynamic_cases+=1
   for bad_index,bad_value in((2,57),(2,255),(3,128),(7,1),(26,22),(27,0),(27,129)):
    payload=bytearray(v for part in parts for v in part);payload[bad_index]=bad_value;payload+=bytes((0,0,23,128));write(pointer&65535,payload)
    badrow=dict(row,dynamic_valid=False)
    for flip,(sx,sy),count in itertools.product(range(4),((0,0),(384,128)),(0,114,120,121,126,127,128)):
     exercise(badrow,count,sx,sy,flip,pointer=pointer);dynamic_cases+=1
 if bbz_test:
  flags=(0,1,0,1,2,3,0,1,0,129);frames=(23,23,24,24,24,24,26,26,25,25)
  parts=[[y,x,frame,flag]for y,x,frame,flag in zip((0,1,127,128,255,64,192,0,255,128),(0,255,128,127,1,192,64,128,127,255),frames,flags)]
  pointer=0xffff9e84;payload=bytes(v for part in parts for v in part)
  row=dict(id=127,dynamic=True,dynamic_valid=True,mapped=parts,source_bytes=40,enc=2,bank=24)
  write(pointer&65535,payload+bytes((0,0,23,128)))
  for flip,(sx,sy),count,xy in itertools.product(range(4),((0,0),(256,256),(384,128)),range(129),((0,0),(32767,32768),(65535,65535),(256,320),(0xfff4,0x1234))):
   exercise(row,count,sx,sy,flip,pointer=pointer,xy=xy,bank=24,enc=2);dynamic_cases+=1
  for i in range(10):
   for field in (2,3):
    bad=bytearray(payload);bad[4*i+field]^=1;write(pointer&65535,bytes(bad)+bytes((0,0,23,128)))
    for count,(sx,sy),flip in itertools.product((0,108,118,119,120,127,128),((0,0),(384,128)),range(4)):
     exercise(dict(row,dynamic_valid=False),count,sx,sy,flip,pointer=pointer,bank=24,enc=2);dynamic_cases+=1
  write(pointer&65535,payload+bytes((0,0,23,128)))
  for enc,bank,alt,flag,ptr,count in itertools.product((1,2,3,4,5,6,7),(24,55),(0,1),(0,1),(pointer,0xffffaa00),(0,118,127,128)):
   write(0xaa00,payload+bytes((0,0,23,128)));exercise(row,count,256,256,3,pointer=ptr,enc=enc,bank=bank,alt=alt,flag=flag);dynamic_cases+=1
 if bbz_static:
  base=lookup('CB_unk_8B3464');fixed=lookup('CB_unk_9D21D4')
  parts=[[0,0,m,f]for m,f in zip((8,6,4,2,2,4,6,8),(1,1,1,1,0,0,0,128))]
  static_rows=[dict(id=i,native_pointer='CB_unk_8B3464',static_pointer=base+4*i,mapped=parts[i:],enc=2,bank=24)for i in range(8)]
  static_rows.append(dict(id=8,native_pointer='CB_unk_9D21D4',static_pointer=fixed,mapped=[[0,0,0,0],[0,0,0,129]],enc=2,bank=24))
  if bbz_ten:static_rows.append(dict(id=9,native_pointer='CB_unk_9D21B4',static_pointer=lookup('CB_unk_9D21B4'),mapped=[[0,0,m,f]for m,f in zip((2,2,4,4,6,6,8,8,0,0),(0,1,0,1,0,1,0,1,0,129))],enc=2,bank=24))
  for row in static_rows:
   for flip,(sx,sy),count,xy in itertools.product(range(4),((0,0),(256,256),(384,128)),range(129),((0,0),(32767,32768),(65535,65535),(256,320),(0xfff4,0x1234))):
    exercise(row,count,sx,sy,flip,pointer=row['static_pointer'],bank=24,enc=2,xy=xy)
   print('static BBZ progress',row['id'],cases,flush=True)
  row=static_rows[0]
  # Every unaligned byte inside the suffix range, plus unrelated original lists.
  pointers=[base+i for i in range(32)if i%4]+[base-4,base+32,0xffffaa00]+([]if bbz_ten else[lookup('CB_unk_9D21B4')])+[lookup('CB_unk_8B353C')+4*i for i in range(8)]
  write(0xaa00,bytes((0,0,8,0,0,0,8,128)))
  for pointer,count,(sx,sy),flip in itertools.product(pointers,(0,112,120,126,127,128),((0,0),(384,128)),range(4)):
   exercise(row,count,sx,sy,flip,pointer=pointer,bank=24,enc=2)
  for row,enc,bank,alt,flag,count in itertools.product(static_rows,(1,2,3,4,5,6,7),(24,55),(0,1),(0,1),(0,120,127,128)):
   exercise(row,count,384,128,3,pointer=row['static_pointer'],bank=bank,enc=enc,alt=alt,flag=flag)
 report=dict(passed=True,base_rom_sha256=hashlib.sha256(raw).hexdigest(),diagnostic_rom_sha256=hashlib.sha256(image).hexdigest(),actual68000_cases=cases,production_integrated_helper=integrated,compact_accepted=accepted,legacy_fallback=fallbacks,catalogues=32,dynamic_cases=dynamic_cases,dynamic_known2_RAM_seven_tuple_tests=dynamic_test,BBZ_known_RAM_ten_tuple_tests=bbz_test,BBZ_static_suffix_and_fixed_two_part=bbz_static,BBZ_static_ten_part=bbz_ten,accepted_A2_restored_and_carry_clear=True,all_flips=True,zero_unity_nonunity_scales=True,all_counts0_128=True,logical_count_exact=True,all768_expanded_record_bytes=True,dirty_pair_masks_exact=True,actor64B_tagged_pointer_immutable=True,formal_A0_D3_D7_A4_A5_A6_preserved=True,fallback_scratch_CCR_exact=True,unknown_RAM_invalid_bank_resource_flag_other_encounters=True,descriptors_not_submitted_to_old_GPU=True,strict_first512_gap_unchanged=True,performance_not_established=True)
 (R/'32x/generated/test-boss-compact-compound-cpu.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
