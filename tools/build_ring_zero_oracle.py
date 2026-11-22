"""Build test-only original-trajectory oracle and96-pair candidate from stage16."""
import sys,os,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');from test_32x_sonic import address
root=Path.cwd();f=root/'TEMPfolder/ring-zero';f.mkdir(exist_ok=True);base=Path('TEMPfolder/aa-engine16.32x').read_bytes();rom=bytearray(base)
asm=f""" org $7F000
 movea.l a0,a1
 moveq #0,d5
 move.w ($FFFFFE20).w,d5
 moveq #32,d0
 cmp.w d0,d5
 bcs.s below
 move.w d0,d5
below:
 subq.w #1,d5
 lea ($FFFFD940).w,a2
 move.b #-1,($FFFFFEC6).w
 move.w #$288,d4
 bra.s make
loop:
 movea.l a2,a1
scan:
 cmpa.w #$F500,a1
 bhs.w reset
 tst.l (a1)
 beq.s free
 lea 74(a1),a1
 bra.s scan
free:
 lea 74(a1),a2
make:
 move.l #${address('RingLoss'):X},(a1)
 move.w #$0808,$1E(a1)
 move.w $10(a0),$10(a1)
 move.w $14(a0),$14(a1)
 move.l #${address('Map_Ring'):X},$C(a1)
 move.l #$018027B2,$8(a1)
 move.l #$44020008,$4(a1)
 move.b #$47,$28(a1)
 tst.w d4
 bmi.s store
 move.w d4,d0
 jsr (${address('CalcSine'):X}).l
 move.w d4,d2
 lsr.w #8,d2
 asl.w d2,d0
 asl.w d2,d1
 move.w d0,d2
 move.w d1,d3
 addi.b #$10,d4
 bcc.s store
 subi.w #$80,d4
 bcc.s store
 move.w #$288,d4
store:
 move.w d2,$18(a1)
 move.w d3,$1A(a1)
 neg.w d2
 neg.w d4
 dbf d5,loop
reset:
 clr.w ($FFFFFE20).w
 move.b #$80,($FFFFFE1D).w
 clr.b ($FFFFFE1B).w
 move.w #$C6,d0
 jsr (${address('PlaySound_Special'):X}).l
 jmp (${address('RLoss_Bounce'):X}).l
"""
(f/'oracle.asm').write_text(asm);p=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-',f'{f}/oracle.asm,{f}/oracle.bin'],capture_output=True);assert not p.returncode,p.stdout
payload=(f/'oracle.bin').read_bytes();assert len(payload)<0x800;assert rom[0x7f000:0x7f000+len(payload)]==bytes([255])*len(payload);rom[0x7f000:0x7f000+len(payload)]=payload;struct.pack_into('>HI',rom,address('RLoss_Count'),0x4ef9,0x7f000)
struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);(f/'oracle.32x').write_bytes(rom)
rom=bytearray(base);a=address('RLoss_Count');area=bytes(rom[a:a+256]);positions=[i for i in range(len(area)-1) if area[i:i+2]==bytes.fromhex('47fa')];assert len(positions)==1,positions;at=a+positions[0];rom[at:at+4]=bytes.fromhex('367c9c00');struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);(f/'candidate.32x').write_bytes(rom)
