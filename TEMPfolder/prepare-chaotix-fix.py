from pathlib import Path
p=Path('F:/SonLVL/Dissasemblies/chaotix-modified/src/main.asm');s=p.read_text();original=Path('F:/SonLVL/Dissasemblies/chaotix-master/src/main.asm').read_text();a=s.index('SegaScreen:\n');b=s.index('loc_8834B2:\n',a);oa=original.index('SegaScreen:\n');ob=original.index('loc_88348C:\n',oa);end=s.index('loc_88351C:\n',b)
stub='''; Keep the original SEGA hardware, sound and renderer initialization.
; Skip its presentation, then let the entire title initialization complete.
 jmp TitleScreen

Comparison_EnterSelect:
; Use the same controller setup and stack reset as the original title Start.
 moveq #0,d0
 move.b byte_FFFFCE,d0
 move.w d0,p1_ctrl_config
 move.w #$FE00,d0
 move.b byte_FFFFCF,d0
 move.w d0,p2_ctrl_config
 st debug_enabled
 st stage_select_enabled
 move.w #$30,scene_id
 clr.l scene_sub_id
 movea.l MARS_ROM_FIXED,sp
 jmp GameLoop
 dcb.b $88351C-*,0

'''
s=s[:a]+original[oa:ob]+stub+s[end:]
old='\tjsr\tReadControllers\n\tbra.w\tloc_883AC0';assert old in s;s=s.replace(old,'\tjsr\tReadControllers\n\tbra.w\tComparison_EnterSelect',1)
Path('TEMPfolder/chaotix-compare2-main.asm').write_text(s)
