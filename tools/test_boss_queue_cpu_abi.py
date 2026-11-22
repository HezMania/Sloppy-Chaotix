"""Actual68000 raw queue equivalence against an immutable prior ROM.

Run capture on the reviewed old ROM, then compare on the candidate. Capturing
is restricted to B9E6, before both CPU-only optimizations. No graphics/deadline
predicate is altered; all768 native record bytes and register/CCR results are
compared. A3's frame-map pointer is normalized to its equivalent source entry.
"""
import hashlib,json,os,struct,subprocess,sys
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
BASELINE='b9e6cf760bffe14ffe4386c63662f43174edcfbf4d4e17b033e8c0854768af71'

def main(capture=False):
 n=f.Native('auto',executor_address=0xa600);c=n.c
 queue_target=f.address('CB_Queue');ram_bytes=0
 if os.environ.get('BOSS_QUEUE_RAM')=='1':
  from boss_queue_ram_probe import install
  labels,ram_bytes=install(c);queue_target=labels['CB_Queue']
 # Explicit initial X/CCR after register load, independent of the mailbox CMP.
 stem=R/f'TEMPfolder/queue-abi-executor-{os.getpid()}'
 stem.with_suffix('.asm').write_text(''' org $FFFFA600
 move.w #$2700,sr
wait:
 move.w ($FFFFA3D0).w,d0
 cmp.w ($FFFFA3D2).w,d0
 beq.s wait
 move.w d0,($FFFFA3DA).w
 movem.l ($FFFFA400).w,d0-d7/a0-a6
 move.w ($FFFFA3DC).w,ccr
 jsr (a5)
 movem.l d0-d7/a0-a6,($FFFFA500).w
 move.w sr,($FFFFA53C).w
 move.w ($FFFFA3DA).w,($FFFFA3D2).w
 bra.s wait
''')
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not p.returncode,p.stdout+p.stderr
 for i,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa600+i,b)
 depth_sweep=os.environ.get('BOSS_QUEUE_DEPTH_SWEEP')=='1'
 reference=R/('TEMPfolder/boss-queue-depth-abi-reference.json'if depth_sweep else'TEMPfolder/boss-queue-cpu-abi-reference.json')
 sha=hashlib.sha256(n.image).hexdigest()
 if capture:assert sha==BASELINE,'Only immutable pre-optimization B9E6 may define reference outputs'
 prior=None if capture else json.loads(reference.read_text())['rows']
 rows=[];index=0
 frame_maps=f.address('CB_FrameMaps')
 for enc in range(2,8):
  table=struct.unpack_from('>I',n.image,frame_maps+(enc-2)*4)[0]
  banks=[bank for bank in range(128) if struct.unpack_from('>hH',n.image,table+bank*4)[0]>=0 and struct.unpack_from('>hH',n.image,table+bank*4)[1]>0]
  for bank in (banks[:1]if depth_sweep else banks):
   for mode,sx,sy in (((0,0,0),)if depth_sweep else((0,0,0),(1,0,0),(1,256,256),(1,384,256),(1,256,384),(5,0,0))):
    for variant in (range(512)if depth_sweep else range(4)):
     flip=0 if depth_sweep else variant
     priority=variant//2 if depth_sweep else 0x70
     for count in(0,15,126,128):
      # Body split on the full-list path is not the CPU optimization here;
      # retain safe initial A2 for the unchanged sliced-bank helper contract.
      for j in range(64):c.byte(0xa800+j,0)
      c.byte(0xa805,0x80);c.byte(0xa804,priority);c.byte(0xa812,mode);c.byte(0xa813,bank);c.byte(0xa820,0);c.byte(0xa821,flip)
      c.word(0xa808,0xfff4);c.word(0xa80c,0x1234);c.word(0xa83c,sx);c.word(0xa83e,sy)
      c.byte(0xff8d,enc);c.word(0xf590,count);c.word(0xf594,0);c.word(0x9cb4,0)
      for j in range(768):c.byte(0xc800+j,(j*37+index)&255)
      for j in range(8):c.byte(0xcfd0+j,0)
      regs=[0x11330000+i*0x10101 for i in range(15)]
      regs[10]=0xffffc800+min(count,127)*6;regs[13]=queue_target;regs[14]=0xffffa800
      for j,v in enumerate(regs):n.long(0xa400+j*4,v)
      c.word(0xa3dc,0x10 if index&1 else 0)
      token=(c.word(0xa3d0)+1)&65535;c.word(0xa3d0,token)
      for _ in range(3):
       c.run(1)
       if c.word(0xa3d2)==token:break
      assert c.word(0xa3d2)==token,('stall',enc,bank,mode,count)
      result=[n.readlong(0xa500+j*4) for j in range(15)]
      # A5 is the call target; A3 is a relocated ROM frame-map entry.
      result[13]=0;assert result[11]==table+bank*4,(enc,bank,result[11],table)
      result[11]=bank*4
      row=dict(case=[enc,bank,mode,sx,sy,flip,count,index&1],regs=result,ccr=c.word(0xa53c)&31,count=c.word(0xf590),dirty=c.word(0xf594),pairs=bytes(c.byte(0xcfd0+j) for j in range(8)).hex(),records=bytes(c.byte(0xc800+j) for j in range(768)).hex())
      if depth_sweep:row['priority']=priority
      if prior is not None:assert row==prior[index],('queue ABI',index,row['case'],[(k,row[k],prior[index][k]) for k in row if row[k]!=prior[index][k]])
      rows.append(row);index+=1
 report=dict(passed=True,cases=index,rom_sha256=sha,reference_rom_sha256=BASELINE,all768_record_bytes=True,allGPRs_and_CCR=True,relocated_A3_normalized=True,test_only_RAM_bytes=ram_bytes,all256_priorities=depth_sweep,performance_not_established=True)
 if capture:reference.write_text(json.dumps(dict(**report,rows=rows)))
 else:(R/('32x/generated/test-boss-queue-depth-abi.json'if depth_sweep else'32x/generated/test-boss-queue-cpu-abi.json')).write_text(json.dumps(report,indent=2))
 print(json.dumps(report),flush=True)

if __name__=='__main__':main('--capture' in sys.argv)
