"""Actual 68000 SSZ SAT append against retail six-byte machinery mappings."""
import hashlib,json,os,struct,subprocess,itertools
from pathlib import Path
import test_spring2 as nativ
R=Path(__file__).resolve().parents[1]

def main():
 n=nativ.Native('auto',executor_address=0xa600);c=n.c
 raw=(R.parent/'chaotix-master/out/chaotix.32x').read_bytes();parts=[];at=0x2d22da
 while True:
  y,tile,x=struct.unpack_from('>HHH',raw,at);at+=6;parts.append((y,tile,x))
  if x&0x8000:break
 assert len(parts)==29 and at==0x2d2388
 stem=R/f'TEMPfolder/ssz-md-append-{os.getpid()}'
 stem.with_suffix('.asm').write_text(f''' org $FFFFA800
 moveq #0,d5
 move.w ($FFFFA700).w,d5
 lea ($FFFFB800).w,a2
 jsr (${nativ.address('CB_AppendSSZMD'):X}).l
 rts
''')
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',f'{stem.with_suffix(".asm")},{stem.with_suffix(".bin")}'],capture_output=True);assert not p.returncode,p.stdout+p.stderr
 for i,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa800+i,b)
 lookup=nativ.address;nativ.address=lambda name:0xffffa800 if name=='TestAppend'else lookup(name)
 for actor in range(0xd940,0xf500,74):n.blank(actor)
 obj=0xd940;data=obj+8;n.long(obj,lookup('CB_Actor'));c.word(data+0x24,0x404);n.long(data+0x10,lookup('CB_unk_9D22DA'));c.word(data+4,0x8080);c.word(data+0x20,436)
 c.word(0xf700,96);c.word(0xf704,160);cases=[]
 for mapping,state in ((0x9d22da,0x404),(0x9d2294,0xe02),(0x9d229a,0xe04),(0x9d22a0,0xe08),(0x9d22b6,0xe02),(0x9d22c2,0xe06),(0x9d22ce,0xe02)):
  parts=[];at=mapping-0x700000
  while True:
   y,tile,x=struct.unpack_from('>HHH',raw,at);at+=6;parts.append((y,tile,x))
   if x&0x8000:break
  c.word(data+0x24,state);n.long(data+0x10,lookup('CB_unk_'+f'{mapping:X}'))
  for encounter in(3,2):
   c.byte(0xff8d,encounter)
   for (wx,wy),base in itertools.product(((248,272),(-400,-50),(321,250),(0,-200)),(0,436)):
    c.word(data+0x20,base)
    c.word(data+8,wx);c.word(data+12,wy)
    for count in range(81):
     c.word(0xa700,count)
     for i in range(648):c.byte(0xb7fc+i,0x5a)
     before=bytes(c.byte(0xb7fc+i)for i in range(648));out=n.call('TestAppend')
     draws=min(len(parts),max(0,79-count))if encounter==3 else 0
     expected=bytearray(before)
     for i,(y,tile,x)in enumerate(parts[:draws]):
      px=(x+wx-96+128)&511;py=(y+wy-160+128)&1023
      expected[4+i*8:12+i*8]=struct.pack('>HBBHH',py,(y>>12)&15,count+i+1,(tile+436)|0x8000,px or 1)
     actual=bytes(c.byte(0xb7fc+i)for i in range(648));assert actual==expected,('SAT bytes/canaries',encounter,wx,wy,count)
     want=n.last_regs.copy();want[5]=count+draws;want[10]=0xffffb800+draws*8
     assert out==want,('SAT append GPR',encounter,count,out,want)
     cases.append((mapping,state,encounter,wx,wy,base,count))
 # Both native components deliberately occupy fixed-first physical slots.
 # Retail SAT requires animated-first priority independent of that slot order.
 combined=0;c.byte(0xff8d,3)
 second=obj+74;sd=second+8;n.long(second,lookup('CB_Actor'))
 c.word(data+0x24,0x404);n.long(data+0x10,lookup('CB_unk_9D22DA'))
 c.word(data+8,248);c.word(data+12,272);c.word(data+0x20,0)
 for animated in (0x9d2294,0x9d229a,0x9d22a0,0x9d22b6,0x9d22c2,0x9d22ce):
  c.word(sd+0x24,0xe02);n.long(sd+0x10,lookup('CB_unk_'+f'{animated:X}'))
  c.word(sd+8,256);c.word(sd+12,280);c.word(sd+0x20,0)
  ordered=[]
  for mapping,wx,wy in ((animated,256,280),(0x9d22da,248,272)):
   at=mapping-0x700000
   while True:
    y,tile,x=struct.unpack_from('>HHH',raw,at);at+=6;ordered.append((y,tile,x,wx,wy))
    if x&0x8000:break
  for count in range(81):
   c.word(0xa700,count)
   for i in range(648):c.byte(0xb7fc+i,0x5a)
   expected=bytearray(c.byte(0xb7fc+i)for i in range(648));draws=min(len(ordered),max(0,79-count))
   for i,(y,tile,x,wx,wy)in enumerate(ordered[:draws]):
    expected[4+i*8:12+i*8]=struct.pack('>HBBHH',(y+wy-160+128)&1023,(y>>12)&15,count+i+1,(tile+436)|0x8000,((x+wx-96+128)&511)or 1)
   regs=n.call('TestAppend');actual=bytes(c.byte(0xb7fc+i)for i in range(648));assert actual==expected,('retail combined priority',animated,count)
   wanted=n.last_regs.copy();wanted[5]=count+draws;wanted[10]=0xffffb800+draws*8;assert regs==wanted
   combined+=1
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),actual_68000_cases=len(cases)+combined,combined_order_cases=combined,animated_before_fixed_retained=True,retail_mapping_frames=7,retail_mapping_piece_counts=[29,1,1,1,2,2,2],original_mapping_and_coordinates=True,all_capacity_prefixes_0_through_80=True,all_GPR_except_A2_D5_preserved=True,SAT_canaries=True,non_SSZ_noop=True,native_priority_bit_normalized_above_foreground=True,scope='Native SAT correctness and capacities; no NTSC claim.')
 (R/'32x/generated/test-ssz-md-sprite-append.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
if __name__=='__main__':main()
