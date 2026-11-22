import sys,json,struct,re,subprocess,os
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
from test_32x_sonic import address
r=Path.cwd();base=Path(os.environ.get('AA_TEST_ROM',r/'TEMPfolder/aa-engine3.32x')).read_bytes();folder=r/'TEMPfolder/aa-resident-atlas-queue';folder.mkdir(exist_ok=True);report={}
def u16(b,p):return struct.unpack_from('>H',b,p)[0]
def u32(b,p):return struct.unpack_from('>I',b,p)[0]
for act in (0,4):
 rom=bytearray(base);atlas=bytearray();offsets={};seen=set()
 for time in range(4):
  record=address('AA_SceneryRecords')+act*128+time*32;sets=u32(rom,record+20)
  for group in range(3):
   table=u32(rom,sets+group*4)
   for pose in range(u16(rom,table)):
    p=u32(rom,table+2+pose*4)
    for i in range(u16(rom,p+2)):
     field=p+4+i*8
     if field in seen:continue
     seen.add(field);at=u32(rom,field);size=u16(rom,field+6);raw=bytes(rom[at:at+size]);assert len(raw)==size
     if raw not in offsets:offsets[raw]=len(atlas);atlas.extend(raw)
     struct.pack_into('>I',rom,field,0xffff9000+offsets[raw])
 assert len(atlas)<=3072;assert rom[0x87000:0x87c00]==bytes([255])*3072;rom[0x87000:0x87000+len(atlas)]=atlas
 original=bytes(rom[address('AA_AnimateEarly'):address('AA_AnimateEarly')+8]);(folder/'original-prefix.bin').write_bytes(original)
 source=f''' org $7FC00
LoadHook:
 jsr (${address('LevelDataLoad'):X}).l
 cmpi.b #4,($FFFFFE10).w
 bne.s skip
 movem.l d0-d7/a0-a6,-(sp)
 lea ($87000).l,a0
 lea ($FFFF9000).w,a1
 move.w #{len(atlas)//4-1},d0
copy:
 move.l (a0)+,(a1)+
 dbf d0,copy
 move.b #1,($FFFFFF9F).w
 movem.l (sp)+,d0-d7/a0-a6
skip:
 jmp (${address('LoadTilesFromStart'):X}).l
 org $7FD00
ReadyHook:
 tst.b ($FFFFFF9F).w
 beq.s done
 incbin "TEMPfolder/aa-resident-atlas-queue/original-prefix.bin"
 jmp (${address('AA_AnimateEarly')+8:X}).l
done:
 rts
 org $7FE00
FastUpload:
 move.l a5,-(sp)
 jsr (${address('BBZ_UploadArt'):X}).l
 movea.l (sp)+,a5
 rts
'''
 (folder/'hook.asm').write_text(source);p=subprocess.run([str(r/'asm68k.exe'),'/p','/o','ae-','TEMPfolder/aa-resident-atlas-queue/hook.asm,TEMPfolder/aa-resident-atlas-queue/hook.bin'],capture_output=True);assert not p.returncode,p.stdout
 payload=(folder/'hook.bin').read_bytes();assert rom[0x7fc00:0x7ff00]==bytes([255])*768;rom[0x7fc00:0x7fc00+len(payload)]=payload
 first,last=address('LevelDataLoad'),address('LoadTilesFromStart')
 # The two original adjacent BSR.W calls are replaced by one JSR + NOP.
 found=[]
 for at in range(0x10000,0x20000,2):
  if rom[at:at+2]==bytes.fromhex('6100') and rom[at+4:at+6]==bytes.fromhex('6100'):
   if at+2+struct.unpack_from('>h',rom,at+2)[0]==first and at+6+struct.unpack_from('>h',rom,at+6)[0]==last:found.append(at)
 assert len(found)==1,found;rom[found[0]:found[0]+8]=struct.pack('>HIH',0x4eb9,0x7fc00,0x4e71)
 struct.pack_into('>HIH',rom,address('AA_AnimateEarly'),0x4ef9,0x7fd00,0x4e71)
 for direct in (False,True):
  variant=bytearray(rom)
  if direct:
   start=address('AA_AnimateEarly')
   # Search the AA animation loop's preserved-A5 BSR sequence only.
   body=bytes(variant[start:start+256]);matches=list(re.finditer(bytes.fromhex('2f0d6100')+b'..'+bytes.fromhex('2a5f'),body,re.S));assert len(matches)==1
   at=start+matches[0].start();variant[at:at+8]=struct.pack('>HIH',0x4eb9,0x7fe00,0x4e71)
  struct.pack_into('>H',variant,0x18e,sum(struct.unpack('>'+str((len(variant)-512)//2)+'H',variant[512:]))&65535)
  label=f'level{act+1}-'+('direct' if direct else 'staged-control');(folder/(label+'.32x')).write_bytes(variant)
  initial=[]
  def core(region,mode=0,act=0,time=2):
   t.em.test_rom=lambda:bytes(variant);c=t.em.Core(r/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);c.word(0xff84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xff98,time);c.word(0xfe10,0x400+act);c.word(0xfe02,1);c.run(480);initial.append(c.word(0xfe04));return c
  t.core=core;t.OUT=folder/label;t.OUT.mkdir(exist_ok=True)
  try:v=t.busy('auto',act,1,True)
  except AssertionError as e:v=e.args[0]
  v['initial_native_counter']=initial;v['resident_atlas_bytes']=len(atlas);report[label]=v;print(label,v['gameplay_updates'],v['presented_frames'],v['longest_renderer_hold'],v['first64_updates'],initial,len(atlas),flush=True)
(folder/'report.json').write_text(json.dumps(report,indent=2)+'\n')
