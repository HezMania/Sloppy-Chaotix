"""Actual68000 MM activation equivalence: all slots, state bytes, order and failures."""
import os,sys,re,struct,subprocess,json,hashlib,functools,random
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
address=functools.lru_cache(None)(address);ROOT=Path(__file__).resolve().parents[1]
def scenario():
 raw=Path(os.environ['MM_TEST_ROM']).read_bytes();image=bytearray(raw);listing=Path(os.environ['ENGINE_TEST_LISTING']).read_text();block=listing[listing.index('BBZ_LoadObjects:'):listing.index('BBZ_GetObjectList:',listing.index('BBZ_LoadObjects:'))];entry=int(re.search(r'^([0-9A-F]{8})[^\n]*@placement:',block,re.M)[1],16)
 if os.environ.get('MM_SCAN_DIRECT_NEW'):entry=address('MM_ScanPlacements')
 asm=f''' org $7FE00
 tst.b ($FFFFF5C0).w
 beq.s done
 clr.b ($FFFFF5C0).w
 jsr (${address('MM_GetObjectList'):X}).l
 tst.b ($FF7401).l
 beq.s useList
 lea ($FF7600).l,a0
useList:
 lea ($FFFFFC00).w,a2
 lea ($FFFF9F00).w,a4
 moveq #1,d2
 move.w ($FFFFF700).w,d4
 subi.w #128,d4
 move.w ($FFFFF704).w,d5
 subi.w #128,d5
 jsr (${entry:X}).l
 move.b #1,($FF7400).l
done:rts
'''
 name=f'TEMPfolder/mm-scan-oracle-{os.getpid()}';(ROOT/(name+'.asm')).write_text(asm);p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',name+'.asm,'+name+'.bin'],cwd=ROOT,capture_output=True);assert not p.returncode,p.stdout
 hook=(ROOT/(name+'.bin')).read_bytes();assert image[0x7fe00:0x7fe00+len(hook)]==b'\xff'*len(hook);image[0x7fe00:0x7fe00+len(hook)]=hook;struct.pack_into('>I',image,address('VBla_Music')+2,0x7fe00);struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 em.test_rom=lambda:bytes(image);c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xfe10,0x500);c.word(0xfe02,1);c.run(480);c.word(0xf63a,1);c.run(3)
 rand=random.Random(718264);report=[];cams=[(0,0),(1,111),(63,112),(64,127),(127,128),(128,512),(159,1548),(512,8191),(1909,1548),(4096,4096),(32767,32767),(0xfe00,0xff00),(0xff00,0xfff0),(0xff80,0xffff),(0xffff,0),(32,64)]
 # Real integrated builds relocate native callbacks. Canonicalize their
 # Obj_Index identity only; every other object byte remains in the hash.
 callback_ids={address('TTZ_Return'):0x10ffffff}
 for obj_id in range(1,0x80):
  callback=struct.unpack_from('>I',raw,address('Obj_Index')+(obj_id-1)*4)[0]
  if callback:callback_ids.setdefault(callback,0x10000000+obj_id)
 datasets=[]
 for act in range(5):
  for time in range(4):
   data=(ROOT/f'objpos/mm{act+1}-{("morning","day","sunset","night")[time]}.bin').read_bytes();datasets.append((f'actual-{act}-{time}',act,time,data))
 synth=random.Random(33109)
 for count in(0,1,3,127,128,254,255):
  points=sorted(([0,1,127,128,511,512,0xff00,0xff80,0xfffe]+[synth.randrange(65535)for _ in range(count)])[:count])
  if count>=3:points[-3:]=[0xff00,0xff80,0xfffe];points.sort()
  data=b''.join(struct.pack('>HHBB',x,0 if i==0 or i>=count-3 else (i*73)&8191,0xa5 if i==0 or i>=count-3 else (0xa5,0xa6,0xe5,0xe7,0xe8,0xee,0xef)[i%7],i&255)for i,x in enumerate(points))+bytes.fromhex('ffff00000000')
  datasets.append((f'synthetic-{count}',0,0,data))
 points=list(range(0,512,32))
 data=b''.join(struct.pack('>HHBB',x,0,(0,0x80,0xa5,0,0xa6,0,0xa5,0x80)[i%8],i)for i,x in enumerate(points))+bytes.fromhex('ffff00000000')
 datasets.append(('synthetic-ID0',0,0,data))
 for label,act,time,data in datasets:
  xs=[struct.unpack_from('>H',data,i)[0]for i in range(0,len(data)-6,6)];assert xs==sorted(xs);count=len(xs)
  custom=label.startswith('synthetic')
  c.byte(0x7401,int(custom))
  if custom:
   for i,value in enumerate(data):c.byte(0x7600+i,value)
  for camera in cams:
   for profile,free_count in enumerate((96,0,3,1,0,0) if custom else (96,0,3,1)):
    c.word(0xfe10,0x500+act);c.word(0xff8e,time*2);c.word(0xf700,camera[0]);c.word(0xf704,camera[1]);c.word(0xf77a,0)
    c.word(0xf76e,camera[0]&0xffc0);c.word(address('v_bbz_opl_y')&65535,camera[1]&0xffc0)
    states=bytes((rand.randrange(256) if profile>=2 else rand.randrange(128))for _ in range(384));active=bytes(rand.randrange(256) if profile==3 else 0 for _ in range(32));slots=bytearray(rand.randrange(256)for _ in range(96*74));free=set(rand.sample(range(96),free_count))
    for n in range(96):slots[n*74:n*74+4]=(0 if n in free else address('TTZ_Return')).to_bytes(4,'big')
    if profile==4:
     states=bytearray(states)
     for i,x in enumerate(xs):states[3+i]=(states[3+i]|128) if x<512 else (states[3+i]&127)
    if profile==5:
     states=bytearray(states)
     for i in range(count):states[3+i]|=128
     start=(camera[0]-128)&65535
     high=next((i for i,x in enumerate(xs) if start>64768 and x>=start),None)
     if high is not None:states[3+high]&=127
    for i,b in enumerate(states):c.byte(0xfc00+i,b)
    for i,b in enumerate(active):c.byte(0x9f00+i,b)
    for i,b in enumerate(slots):c.byte(0xd940+i,b)
    c.byte(0x9f41,0);c.byte(0x7400,0);c.byte(0xf5c0,1);c.run(3);assert c.byte(0x7400)==1,('Hook did not finish',act,time,camera,profile)
    # All258 valid ordinal/header bytes and62 following canaries are
    # compared. FD40..FDFF is the native return-stack region, not placement
    # state; a deeper helper naturally leaves different popped return PCs.
    objects=bytearray(c.byte(a)for a in range(0xd940,0xf500))
    for slot in range(0,len(objects),74):
     callback=int.from_bytes(objects[slot:slot+4],'big')
     if callback in callback_ids:objects[slot:slot+4]=callback_ids[callback].to_bytes(4,'big')
    actual=objects+bytes(c.byte(a)for a in range(0xfc00,0xfd40))+bytes(c.byte(a)for a in range(0x9f00,0x9f20))+bytes(c.byte(a)for a in range(0x9f41,0x9f4e))+bytes(c.byte(a)for a in range(0xf76e,0xf770))
    report.append([label,act,time,*camera,profile,hashlib.sha256(actual).hexdigest()])
    if os.environ.get('MM_SCAN_DUMP') and len(report)==int(os.environ.get('MM_SCAN_DUMP_CASE','17')):Path(os.environ['MM_SCAN_DUMP']+'.bin').write_bytes(actual)
  print('Checked',act+1,time,count,'placements',flush=True)
 Path(os.environ['MM_SCAN_OUTPUT']).write_text(json.dumps(report));return dict(rom_sha256=hashlib.sha256(raw).hexdigest(),actual_native_cases=len(report),variants=20,synthetic_counts=[0,1,3,127,128,254,255],sorted_duplicates_preserved=True,all258_state_bytes_plus62_canaries_and96_object_slots_compared=True,word_wrap_and_allocation_failures=True)
if __name__=='__main__':
 try:print('REPORT '+json.dumps(scenario()),flush=True);os._exit(0)
 except BaseException:traceback=__import__('traceback');traceback.print_exc();sys.stderr.flush();os._exit(1)
