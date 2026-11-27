"""Actual68000 BBZ stable-table reuse versus the same original miss path.

The CPU mailbox holds the publisher; this is RAM/register correctness, not NTSC.
"""
import ctypes as C,hashlib,itertools,json,math,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 raw=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();target=f.address('CB_BBZReuseHScroll');first=raw[target:target+8]
 assert first[:2]==bytes.fromhex('41f8')and first[4:6]==bytes.fromhex('43f8'),first.hex()
 stem=R/f'TEMPfolder/bbz-scroll-counter-{os.getpid()}'
 stem.with_suffix('.asm').write_text(' org $95700\n move.w sr,-(sp)\n move.l d0,-(sp)\n addq.w #1,($FF7E70).l\n move.l (sp)+,d0\n move.w (sp)+,ccr\n dc.b '+','.join('$%02X'%b for b in first)+f'\n jmp (${target+8:X}).l\n')
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not p.returncode,p.stdout+p.stderr
 blob=stem.with_suffix('.bin').read_bytes();assert raw[0x95700:0x95700+len(blob)]==b'\xff'*len(blob)
 image=bytearray(raw);image[0x95700:0x95700+len(blob)]=blob;image[target:target+8]=struct.pack('>HIH',0x4ef9,0x95700,0x4e71)
 struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 out=R/'TEMPfolder/boss-bbz-hscroll-cpu-control.32x';out.write_bytes(image);os.environ['SPRING_TEST_ROM']=str(out)
 n=f.Native('auto',executor_address=0xa600);c=n.c;ram=C.addressof(c.ram)
 for a in range(0x7b80,0x7c00,2):c.word(a,0)
 c.word(0x3c00,0);c.word(0x4e00,0);c.word(0xf5ac,0)
 def read(a,size):
  b=C.string_at(ram+a,size);d=bytearray(size);d[::2]=b[1::2];d[1::2]=b[::2];return bytes(d)
 def write(a,data):
  b=bytearray(len(data));b[::2]=data[1::2];b[1::2]=data[::2];C.memmove(ram+a,bytes(b),len(b))
 def setup(x,y,oldbg,shift,act=4,epoch=1,enc=2,owner=0x4250,mode=2,fifo=1,main=1,debug=0,pause=0):
  c.byte(0xff8d,enc);c.word(f.address('v_screenposx')&65535,x);c.word(f.address('v_screenposy')&65535,y)
  c.word(0xf5aa,owner);c.word(0x7b82,mode);c.word(0x7b84,epoch);c.word(0x7bda,fifo);c.byte(0x7d79,main);c.word(0xfe08,debug);c.word(0xf63a,pause)
  # Use symbol addresses for the source fields, never assume numeric aliases.
  c.byte(f.address('v_act')&65535,act);c.word(f.address('v_bgscreenposy')&65535,oldbg);c.word(f.address('v_scrshifty')&65535,shift);c.word(f.address('f_pause')&65535,pause)
  c.word(f.address('v_bg1_scroll_flags')&65535,0x55aa);c.word(0x7e70,0)
 def result():return read(0xcc00,896),read(f.address('v_bgscroll_buffer')&65535,14),c.word(f.address('v_bgscreenposy')&65535),c.word(f.address('v_bgscrposy_dup')&65535),c.word(f.address('v_bg1_scroll_flags')&65535)
 cases=hits=0
 def exercise(x,y,oldbg,shift,expected=True,key_miss=None,**context):
  nonlocal cases,hits
  setup(x,y,oldbg,shift,**context);c.word(0x7d56,0);write(0xcc00,bytes((i*37+19)&255 for i in range(896)))
  refregs=n.call('BBZ_Deform',d2=0x12345678,d3=0x87654321);refccr=n.sr&31;reference=result();key=bytearray(read(0x7d50,8))
  if key_miss is not None:key[key_miss]^=1
  key=bytes(key)
  setup(x,y,oldbg,shift,**context);write(0xcc00,reference[0]);write(f.address('v_bgscroll_buffer')&65535,reference[1]);write(0x7d50,key)
  regs=n.call('BBZ_Deform',d2=0x12345678,d3=0x87654321)
  assert result()==reference,('Table/source mismatch',x,y,oldbg,shift,context)
  assert regs==refregs and n.sr&31==refccr,('GPR/CCR',x,y,context,[(i,a,b)for i,(a,b)in enumerate(zip(refregs,regs))if a!=b],refccr,n.sr&31,hex(regs[0]),hex(regs[3]),hex(regs[6]))
  assert bool(c.word(0x7e70))==expected,('Reuse execution guard',x,y,context,c.word(0x7e70),key.hex())
  cases+=1;hits+=expected
 ys=sorted(set([0,0x15f,0x160,0x161,0xffff,0x7fff,0x8000]+[0x160+math.ceil(g*89/12)for g in range(385)]))
 for x,y,oldbg,shift in itertools.product((0,48,0xe00,0x7fff,0x8000,0xffff),ys,(0,383),(0x100,0xff00)):exercise(x,y,oldbg,shift)
 for k,values in dict(act=(0,1,2,3,5),enc=(1,3,4,5,6,7),owner=(0,1),mode=(0,1),fifo=(0,),main=(0,),debug=(1,)).items():
  for value in values:exercise(0xe00,0x3b0,0,0x100,False,**{k:value})
 for key_miss,x,y in itertools.product((0,2,4,6),(0,0xe00,0xffff),(0x160,0x3b0,0x430)):
  exercise(x,y,0,0x100,False,key_miss=key_miss)
 for epoch in(0,65535):exercise(0xe00,0x3b0,383,0xff00,True,epoch=epoch)
 ordinary_canaries=0
 for x,y in itertools.product((0,0xe00,0xffff),(0,0x3b0,0x430,0xffff)):
  setup(x,y,0,0x100,enc=0,owner=0,mode=0,main=0)
  canary=bytes((i*29+71)&255 for i in range(16));write(0x7d50,canary)
  n.call('BBZ_Deform',d2=0x12345678,d3=0x87654321)
  assert read(0x7d50,16)==canary and not c.word(0x7e70),'Ordinary terrain cache aliases touched'
  ordinary_canaries+=1
 report=dict(passed=True,base_rom_sha256=hashlib.sha256(raw).hexdigest(),actual68000_cases=cases,actual_reuse_hits=hits,all896_table_bytes=True,ordinary_chunk_canary_cases=ordinary_canaries,bgscroll14_bytes=True,bgY_and_scroll_flags=True,all_GPR_CCR=True,all_BG_eightline_phases_and_clamp=True,wrap_cameraX=True,no_GPU_submission=True,NTSC_not_established=True)
 (R/'32x/generated/test-boss-bbz-hscroll-keys.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
