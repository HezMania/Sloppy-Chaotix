"""Real pending-palette capacity parity after compact-vs-original compounds."""
import ctypes as C,hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 os.environ['SPRING_TEST_ROM']=str(R/os.environ.get('BOSS_COMPACT_CPU_CONTROL','TEMPfolder/boss-compact-native-cpu-control.32x'));n=f.Native('auto',executor_address=0xa600);c=n.c;lookup=f.address
 integrated=os.environ.get('BOSS_COMPACT_CPU_INTEGRATED')=='1'
 stem=R/f'TEMPfolder/compact-palette-{os.getpid()}';stem.with_suffix('.asm').write_text(f' org $FFFFA780\n move.w ($FFFFB904).l,($FFFFF590).w\n jsr (${lookup("CB_FlushPalette"):X}).l\n rts\n');p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not p.returncode,p.stdout+p.stderr
 for i,v in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa780+i,v)
 if integrated:
  stub=R/f'TEMPfolder/compact-source-gate-{os.getpid()}'
  stub.with_suffix('.asm').write_text(f' org $FFFFA7A0\n move.w ($FFFFB900).l,($FFFFF590).w\n move.w ($FFFFB902).l,($FFFF7BF4).l\n lea ($FFFFA800).w,a6\n lea ($FFFFC800).w,a2\n jsr (${lookup("CB_QueueCompound"):X}).l\n rts\n')
  p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stub.with_suffix('.asm'))+','+str(stub.with_suffix('.bin'))],capture_output=True);assert not p.returncode,p.stdout+p.stderr
  for i,v in enumerate(stub.with_suffix('.bin').read_bytes()):c.byte(0xa7a0+i,v)
 f.address=lambda k:(0xffffa7a0 if integrated else 0x95700)if k=='Compact'else 0x95760 if k=='Original'else 0xffffa780 if k=='Palette'else lookup(k)
 ram=C.addressof(c.ram)
 def read(a,size):
  b=C.string_at(ram+a,size);d=bytearray(size);d[::2]=b[1::2];d[1::2]=b[::2];return bytes(d)
 cases=0
 dynamic=os.environ.get('BOSS_COMPACT_DYNAMIC_PALETTE')=='1'
 bbz_static=os.environ.get('BOSS_COMPACT_BBZ_STATIC')=='1'
 bbz=os.environ.get('BOSS_COMPACT_BBZ')=='1' or bbz_static
 for start in(range(129)if os.environ.get('BOSS_COMPACT_PALETTE_ALL_COUNTS')=='1'else(0,15,120,124,125,126,127,128)):
  outputs=[]
  for name in('Original','Compact'):
   for i in range(64):c.byte(0xa800+i,0)
   pointer=(0xffff9eb6 if os.environ.get('BOSS_COMPACT_PALETTE_SECOND')=='1'else 0xffff9e9a)if dynamic else lookup('CB_unk_8B74EA');pointer=0xffff9e84 if bbz else pointer;
   if bbz_static:
    sid=int(os.environ.get('BOSS_COMPACT_STATIC_ID','0'));pointer=lookup('CB_unk_9D21B4')if sid==9 else lookup('CB_unk_9D21D4')if sid==8 else lookup('CB_unk_8B3464')+sid*4
   n.long(0xa810,0x1000000|(pointer&0xffffff));
   if dynamic:
    for i in range(7):c.word((pointer&65535)+i*4,i*257);c.word((pointer&65535)+2+i*4,0x1780 if i==6 else 0x1700)
   if bbz:
    for i,(frame,flags)in enumerate(zip((23,23,24,24,24,24,26,26,25,25),(0,1,0,1,2,3,0,1,0,129))):c.word(0x9e84+i*4,i*257);c.word(0x9e86+i*4,(frame<<8)|flags)
   c.byte(0xa805,128);c.byte(0xa820,24 if bbz else 55);c.word(0xa808,100);c.word(0xa80c,200);c.word(0xa83c,384 if os.environ.get('BOSS_COMPACT_PALETTE_NONUNITY')=='1'else 256);c.word(0xa83e,256)
   c.word(0xb900,start);c.word(0xb902,1);c.byte(0xff8d,2 if bbz else 5);c.byte(0x9cb4,0)
   for i in range(768):c.byte(0xc800+i,(i*7+19)&255)
   for i in range(20):c.byte(0x9ca0+i,255)
   n.call(name,d3=0x2000);count=c.word(0xf590);c.word(0xb904,count);n.call('Palette')
   outputs.append((c.word(0xf590),read(0x9ca0,20),read(0xc800+count*6,(128-count)*6)))
  assert outputs[0]==outputs[1],('Persistent palette/count parity',start,outputs)
  cases+=1
 report=dict(passed=True,diagnostic_rom_sha256=hashlib.sha256(n.image).hexdigest(),actual68000_pending_palette_capacity_cases=cases,actual_production_source_gate=integrated,dynamic_inline_source=dynamic or bbz,BBZ_ten_parts=bbz and not bbz_static,BBZ_static_suffix=bbz_static,second_RAM_table=os.environ.get("BOSS_COMPACT_PALETTE_SECOND")=="1",nonunity=os.environ.get("BOSS_COMPACT_PALETTE_NONUNITY")=="1",starts0_15_120_124_125_126_127_128=True,all20_pending_bytes_exact=True,final_logical_count_exact=True,admitted_palette_payloads_exact=True,no_GPU_submission=True,performance_not_established=True)
 (R/'32x/generated/test-boss-compact-palette-capacity.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
