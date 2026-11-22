"""Actual68000 specialized steady SSZ callback vs original generic controller."""
import ctypes as C,hashlib,itertools,json,os,random,struct,subprocess,sys,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c;rng=random.Random(4106);obj=f.O;src=obj+8
 def put(a,b):
  d=bytearray(b)
  if c.xor:d[::2],d[1::2]=b[1::2],b[::2]
  C.memmove(C.addressof(c.ram)+a,bytes(d),len(d))
 def get(a,z):
  b=bytes(c.ram[a:a+z])
  if not c.xor:return b
  d=bytearray(z);d[::2],d[1::2]=b[1::2],b[::2];return bytes(d)
 stem=R/f'TEMPfolder/panel-actor-native-{os.getpid()}'
 stem.with_suffix('.asm').write_text(''' org $FFFFA700
 move.w ($FFFFA3DC).w,($FFFFF590).w
 move.l a1,-(sp)
 movea.l ($FFFFA3E0).w,a1
 pea Returned(pc)
 move.l a1,-(sp)
 movea.l 8(sp),a1
 move.w ($FFFFA3DE).w,ccr
 rts
Returned:
 addq.l #4,sp
 rts
''')
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert p.returncode==0,p.stdout+p.stderr
 put(0xa700,stem.with_suffix('.bin').read_bytes());lookup=f.address;f.address=lambda name:0xffffa700 if name=='ActorStub'else lookup(name)
 alias=lookup('CB_SSZPanelActor');generic=lookup('CB_Actor');poses=lookup('v_mars_objectposes')&65535;pairs=lookup('v_mars_objectpairs')&65535
 snapshots=[];cases=0
 scenarios=[]
 for index,count,synced,ccr in itertools.product(range(12),(0,1,15,16,127,128),(0,1),(0,16,31)):
  scenarios.append((3,0,0x110,0x206,0x80,0x80,index*6,count,synced,ccr,(0x100,0x110)))
 for state,priority,visible,debug in itertools.product((0x200,0x202,0x204,0x206,0x207,0x286,0x287),(0x7f,0x80,0x84),(0,0x80,0xa0),(0,1)):
  scenarios.append((3,debug,0x110,state,priority,visible,66,17,1,31,(0x101,0x111)))
 for enc,kind in itertools.product((1,7,8),(0x110,0x114)):
  scenarios.append((enc,0,kind,0x206,0x80,0x80,0,128,1,16,(0x100,0x110)))
 for sc in scenarios:
  enc,debug,kind,state,priority,visible,index,count,synced,ccr,xy=sc
  record=bytearray(rng.randbytes(74));struct.pack_into('>I',record,0,alias);struct.pack_into('>H',record,8+6,kind);struct.pack_into('>H',record,8+0x24,state);record[12]=priority;record[13]=visible;struct.pack_into('>H',record,16,xy[0]);struct.pack_into('>H',record,20,xy[1]);struct.pack_into('>H',record,8+0x26,index);struct.pack_into('>I',record,8+0x10,0x379);struct.pack_into('>H',record,8+0x20,0x203)
  oldposes=rng.randbytes(768);mask=rng.randbytes(8);context=bytearray(0x180);struct.pack_into('>HH',context,0,0xd000,0xd4a0);struct.pack_into('>HH',context,0x18,0xa280,0xa2c0);outputs=[]
  for target in(generic,alias):
   put(obj,record);put(poses,oldposes);put(pairs,mask);put(0xa240,context);c.byte(0xa272,synced);c.byte(0xff8d,enc);c.word(0xfe08,debug);c.word(0xf700,0xe0);c.word(0xf704,0xa0);c.word(lookup('v_mars_objectdirty')&65535,0);c.word(0xa3dc,count);c.word(0xa3de,ccr);n.long(0xa3e0,target);regs=n.call('ActorStub',a0=obj,d2=0x12345678,d3=0x89abcdef,a2=0xe000)
   data=bytearray(get(obj,74))
   # Guardfallback intentionally retiresalias; initialization legitimately installsit.
   fn=struct.unpack_from('>I',data)[0]
   if fn in(generic,alias):struct.pack_into('>I',data,0,0)
   outputs.append((bytes(data),get(poses,768),get(pairs,8),c.word(0xf590),c.word(lookup('v_mars_objectdirty')&65535),get(0xa240,0x180),regs,n.sr,fn))
  assert outputs[0][:8]==outputs[1][:8],('Callbackfullstate/records/GPR/SR',sc,[(i,a,b)for i,(a,b)in enumerate(zip(outputs[0][:8],outputs[1][:8]))if a!=b][:2])
  fast=enc==3 and not debug and kind==0x110 and state==0x206 and priority==visible==0x80
  if not fast and state!=0x204 and outputs[1][8] in(generic,alias):assert outputs[1][8]==generic,('Fallbackdidnotretirealias',sc)
  cases+=1
 # Loaderclassification must retain source-owned lifetime despite reused byte47.
 loader=0
 for respawn,xy in itertools.product((0,1,66,255),((0,0),(0x7000,0x7000))):
  outputs=[]
  for fn in(generic,alias):
   put(0xd940,bytes(96*74));n.blank(obj);n.long(obj,fn);c.byte(obj+47,respawn);c.word(obj+16,xy[0]);c.word(obj+20,xy[1]);c.byte(0xff8d,3);c.byte(0xfe10,3);c.byte(lookup('v_opl_routine')&65535,2);c.byte(0xa271,1);c.word(lookup('v_opl_screen')&65535,65535);c.word(lookup('v_bbz_opl_y')&65535,65535);c.word((lookup('v_opl_data')&65535)+8,0xff80);n.long(lookup('v_opl_data')&65535,lookup('CB_SSZ_ObjectList'));c.word(0xf700,0x100);c.word(0xf704,0x100)
   n.call('BBZ_LoadObjects');actual=get(obj,74);assert n.readlong(obj)==fn,'Sourcepanelculledasordinaryplacement';outputs.append(actual[4:])
  assert outputs[0]==outputs[1],('Loaderalias',respawn,xy);loader+=1
 rootcases=0
 request=obj+74
 for fn in(generic,alias):
  put(0xd940,bytes(96*74));n.blank(obj);n.blank(request);n.long(obj,fn);c.word(src+0x24,0);n.long(request,lookup('ChaotixBoss'));c.byte(0xff8d,3)
  n.call('ChaotixBoss',a0=request);assert n.readlong(request)==0 and n.readlong(obj)==fn,'Duplicaterootaliasnotrecognized';rootcases+=1
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),callback_cases=cases,all12indices_allcapacityedges_proxyfirstsync_and_full_GPR_SR=True,state_alias_priority_visibility_debug_kind_guards=True,screen14_16_and_all74fields=True,all768queuebytes_dirty_masks=True,loader_cases=loader,root_duplicate_cases=rootcases,first_init4_generic_fields_preserved=True,performance_not_established=True)
 (R/'32x/generated/test-boss-ssz-panel-actor.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
