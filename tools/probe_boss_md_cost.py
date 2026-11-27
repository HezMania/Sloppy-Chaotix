"""Disposable-ROM native HV stamps; no state saves or timing acceptance claims."""
import hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from test_level_entry import request_stage
from boss_md_abi import md_stream_offset
R=Path(__file__).resolve().parents[1]
# Diagnostic-only FF7D80..7DA7; production BBZ keys own FF7D50..7D77.
from boss_diagnostic_scratch import seed_canaries, check_canaries
def main(enc,frames=600):
 path=Path(os.environ['ENGINE_TEST_ROM']);original=path.read_bytes();rom=bytearray(original);base=int(os.environ.get('BOSS_MD_COST_BASE','0x95000'),0)
 assert rom[base:base+512]==b'\xff'*512
 text=f' org ${base:X}\n';patch=[]
 labels=os.environ.get('BOSS_MD_COST_LABELS','CBMD_VBlankBegin,BP_MD_Replay,CBMD_VBlankEnd').split(',');assert len(labels)==3
 for i,label in enumerate(labels):
  target=address(label);needles=[struct.pack('>HI',op,target)for op in(0x4eb9,0x4ef9)];sites=[p for p in range(0,len(rom)-6,2)if rom[p:p+6]in needles]
  assert sites,(label,sites)
  text+=f'''W{i}:
 move.w sr,-(sp)
 move.w ($C00008).l,($FF7D84+{i*4}).l
 move.w (sp)+,sr
 jsr (${target:X}).l
 move.w sr,-(sp)
 move.w ($C00008).l,($FF7D86+{i*4}).l
'''
  if i==1:text+=' addq.w #1,($FF7D90).l\n'
  if i==2:text+=' move.l ($FF7D84).l,($FF7FF0).l\n move.l ($FF7D88).l,($FF7FF4).l\n move.l ($FF7D8C).l,($FF7FF8).l\n move.w ($FF7D90).l,($FF7FFE).l\n addq.w #1,($FF7FFC).l\n'
  text+=' move.w (sp)+,sr\n rts\n';patch.append(sites)
 stem=R/f'TEMPfolder/boss-md-cost-{enc}-{os.getpid()}';stem.with_suffix('.asm').write_text(text)
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',f'{stem.with_suffix(".asm")},{stem.with_suffix(".bin")},,{stem.with_suffix(".lst")}'],capture_output=True);assert not p.returncode,p.stdout+p.stderr
 import re
 listing=stem.with_suffix('.lst').read_text();code=stem.with_suffix('.bin').read_bytes();assert len(code)<512
 rom[base:base+len(code)]=code
 for i,sites in enumerate(patch):
  target=int(re.search(r'^([0-9A-F]{8}).*\bW'+str(i)+':',listing,re.M)[1],16)
  for pos in sites:struct.pack_into('>I',rom,pos+2,target)
 struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
 em.test_rom=lambda:bytes(rom);c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto')
 c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.word(0xff84,1);c.byte(0xff97,0);c.byte(0xffe3,0);c.word(0xfff6,0)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 request_stage(c,(0x504,0x204,0x304,0x404,0x604,0x800,0x800)[enc-1],encounter=enc)
 settled=0
 for _ in range(1800):
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
  settled=settled+1 if c.byte(0xf600)==12 and c.byte(0xff8d)==enc and c.byte(0xd005)==2 else 0
  if settled==120:break
 assert settled==120
 if enc==3:c.byte(0x7d7a,1)
 if enc==5:c.byte(0x7d7c,1)
 if enc==7:c.byte(0x7d7b,1)
 c.word(0x7bd0,1);c.word(0x7b80,2)
 for _ in range(900):
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
  assert not c.word(0x7bac)
  if c.word(0x7b82)==2 and c.word(0x7bae) and (c.word(0x7bb4)<<16|c.word(0x7bb6))>=120:break
 else:raise AssertionError('Pipeline did not prime')
 def elapsed(a,b):
  av,bv=a>>8,b>>8;delta=bv-av
  if delta<0:
   return delta+6 if av>=0xe5 and bv>=0xe5 else delta+256
  return delta+6 if av<=0xea and bv>0xea else delta
 # The repeated E5..EA interval has a further six-line ambiguity.
 seed_canaries(c)
 prior=[c.word(0x7ffc),c.word(0x7ffe)];previous_capture=c.word(0x7d1a);rows=[];last_palette=None;palette_records=palette_unchanged=0
 for f in range(frames):
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
  count=[c.word(0x7ffc),c.word(0x7ffe)];capture=c.word(0x7d1a);stamps=[c.word(0x7ff0+i*2)for i in range(6)]
  if capture!=previous_capture:
   for slot in(0x3c00,0x4e00):
    if c.word(slot+4)!=c.word(0x7b98) or c.word(slot+2)!=c.word(0x7b9a):continue
    used=c.word(slot+12)
    if not md_stream_offset()<=used<=0x1200:continue
    pos=slot+md_stream_offset()
    while pos<slot+used:
     length=c.word(pos);command=c.word(pos+4)<<16|c.word(pos+6)
     if length==128 and command==0xc0000000:
      palette=bytes(c.byte(pos+8+i)for i in range(128));palette_records+=1
      palette_unchanged+=palette==last_palette;last_palette=palette
     pos+=8+(0 if length==65535 else length)
  if count[0]!=prior[0]:rows.append(dict(frame=f,captured=capture!=previous_capture,raw=stamps,begin_lines=elapsed(*stamps[:2]),producer_lines=elapsed(stamps[1],stamps[4]),end_lines=elapsed(*stamps[4:6]),total_lines=elapsed(stamps[0],stamps[5]),replay_lines=elapsed(*stamps[2:4])if count[1]!=prior[1]else None,used=[c.word(0x3c0c),c.word(0x4e0c)]))
  prior=count;previous_capture=capture
 check_canaries(c)
 def stats(key):
  x=[r[key]for r in rows if r[key]is not None];return dict(samples=len(x),average=sum(x)/len(x)if x else None,minimum=min(x)if x else None,maximum=max(x)if x else None)
 report=dict(exact_palette_records=palette_records,exact_palette_unchanged=palette_unchanged,labels=labels,base_sha256=hashlib.sha256(original).hexdigest(),instrumented_sha256=hashlib.sha256(rom).hexdigest(),encounter=enc,frames=frames,stats={k:stats(k)for k in('begin_lines','producer_lines','end_lines','total_lines','replay_lines')},rows=rows,measurement_only=True,performance_acceptance=False)
 (R/(f'TEMPfolder/boss-md-cost-{enc}-'+('main'if labels[0]=='CBMD_VBlankBegin'else labels[0])+'.json')).write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items()if k!='rows'}),flush=True)
if __name__=='__main__':
 try:main(int(sys.argv[1]),int(sys.argv[2])if len(sys.argv)>2 else 600);sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)

