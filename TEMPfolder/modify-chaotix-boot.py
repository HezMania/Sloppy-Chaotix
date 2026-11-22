from pathlib import Path
p=Path('F:/SonLVL/Dissasemblies/chaotix-modified/src/main.asm');s=p.read_bytes().decode('latin1').replace('\r\n','\n');a=s.index('SegaScreen:\n');b=s.index('loc_8834B2:\n',a)
new='''SegaScreen:
; Comparison build: retain hardware/audio startup, then show level select.
; Keep all later ROM addresses unchanged for the original SH-2 binaries.
 jsr LoadSoundDriver
 move #$2700,sr
 lea TitleVDPRegs(pc),a0
 jsr SetupVDPRegs
 move.w #$80,plane_stride
 lea Art_MenuFont,a0
 move.l #$40000000,VDP_CTRL
 jsr NemDec
 clr.w mars_color_queue
 move.w #mars_draw_cmds_end,mars_draw_cmd_slot
 st debug_enabled
 st stage_select_enabled
 move.w #$30,scene_id
 clr.l scene_sub_id
 move #$2300,sr
 jmp GameLoop
 dcb.b $8834B2-*,0

''';p.write_bytes((s[:a]+new+s[b:]).encode('latin1'))

