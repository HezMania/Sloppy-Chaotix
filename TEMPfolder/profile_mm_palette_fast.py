import os,sys,struct,subprocess
from pathlib import Path
r=Path.cwd();os.environ['ENGINE_TEST_LISTING']=str(r/'TEMPfolder/mm-graphics41.lst');sys.path.insert(0,'tools');from test_32x_sonic import address as a
raw=(r/'TEMPfolder/mm-graphics41.32x').read_bytes();base=a('MM_Cycles009B9D5A');assert struct.unpack_from('>H',raw,base)[0]==4
asm=' org $7F400\nFast:\n move.l a4,-(sp)\n'
for slot in range(4):
 dest,frames=struct.unpack_from('>HI',raw,base+2+slot*6);clock=0xfffff650+slot*3;cache=0xfffff660+slot*2;pal=0xfffffb00+dest
 asm+=f''' subq.b #1,(${clock+1:X}).w
 ble.s slow{slot}
 move.w (${cache:X}).w,(${pal:X}).w
 bra.s next{slot}
slow{slot}:
 lea (${clock:X}).w,a3
 lea (${cache:X}).w,a4
 lea (${pal:X}).w,a1
 lea (${frames:X}).l,a2
 bsr.w Advance
next{slot}:
'''
asm+=''' movea.l (sp)+,a4
 rts
Advance:
 tst.b 1(a3)
 beq.s cursor
 moveq #0,d1
 move.w 2(a2),d0
 move.b #4,2(a3)
 bra.s write
cursor:
 moveq #0,d1
 move.b (a3),d1
 lsl.w #2,d1
 moveq #0,d2
 move.b 2(a3),d2
 ext.w d2
 add.w d2,d1
 bge.s read
 move.b #4,2(a3)
 addq.w #8,d1
read:
 move.w 2(a2,d1.w),d0
 move.w (a2,d1.w),d2
 cmpi.w #$FFFF,d2
 bne.s pingpong
 moveq #0,d1
 move.w 2(a2),d0
 bra.s write
pingpong:
 cmpi.w #$FFFE,d2
 bne.s write
 move.b #$FC,2(a3)
 subq.w #8,d1
 move.w 2(a2,d1.w),d0
write:
 move.w (a2,d1.w),d2
 move.w d2,(a4)
 move.w d2,(a1)
 move.b d0,1(a3)
 asr.w #2,d1
 move.b d1,(a3)
 rts
'''
p=r/'TEMPfolder/mm-palette-fast.asm';p.write_text(asm);q=subprocess.run([str(r/'asm68k.exe'),'/p','/o','ae-',str(p)+','+str(p.with_suffix('.bin'))],capture_output=True);assert not q.returncode,q.stdout
im=bytearray(raw);b=p.with_suffix('.bin').read_bytes();assert im[0x7f400:0x7f400+len(b)]==b'\xff'*len(b);im[0x7f400:0x7f400+len(b)]=b
p=im.find(struct.pack('>HI',0x4eb9,a('AA_ApplyPalette')),a('MM_PaletteCycle'),a('MM_AnimateEarly'));assert p>=0;struct.pack_into('>I',im,p+2,0x7f400);struct.pack_into('>H',im,0x18e,sum(struct.unpack('>'+str((len(im)-512)//2)+'H',im[512:]))&65535);(r/'TEMPfolder/mm-palette-fast.32x').write_bytes(im);print('Unrolled4group cachedpalette',len(b))
