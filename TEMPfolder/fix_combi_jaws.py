from pathlib import Path
p=Path('_inc/World Objects.asm');s=p.read_text();old='@follow:move.w obX(a2),obX(a0)\n move.w obY(a2),obY(a0)\n bra.w World_Draw';new='''@follow:
 ; The original second jaw uses bank91 frames2..5, matching the root's
 ; compound animation. Keeping frame2 fixed leaves half of the claw open.
 moveq #0,d0
 move.b obFrame(a2),d0
 subi.w #WORLD_Frame_Claw0,d0
 addi.w #WORLD_Frame_91_2,d0
 bsr.w World_SetFrame
 move.w obX(a2),obX(a0)
 move.w obY(a2),obY(a0)
 bra.w World_Draw''';assert old in s;s=s.replace(old,new,1);p.write_text(s)
p=Path('_inc/Combi Catcher.asm');s=p.read_text();s=s.replace(' move.w #24,$32(a0)\n moveq #WORLD_Frame_Claw0,d0\n bsr.w Combi_SetFrame\n addq.w #1,$30(a0)', ' move.w #24,$32(a0)\n addq.w #1,$30(a0)',1)
s=s.replace('World_CombiReleasePrize:\n subq.w #1,$32(a0)\n bne.s @done','''World_CombiReleasePrize:
 subq.w #1,$32(a0)
 beq.s @deliver
 moveq #0,d0
 move.w $32(a0),d0
 divu.w #6,d0
 andi.w #$FFFF,d0
 addi.w #WORLD_Frame_Claw0,d0
 bsr.w Combi_SetFrame
 rts
@deliver:''',1);p.write_text(s)
# Baseline diagnostic differs only in the World spawn coordinates.
import re,struct
rom=bytearray(Path('sonic-engine.32x').read_bytes());listing=Path('sonic32x.lst').read_text();a=int(re.search(r'^([0-9A-F]{8})[^\n]*\bWorld_Start1:',listing,re.M)[1],16);struct.pack_into('>HH',rom,a,1600,169);struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);Path('TEMPfolder/combi-artifact-baseline.32x').write_bytes(rom)
