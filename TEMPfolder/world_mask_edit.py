from pathlib import Path
p=Path('_inc/World Objects.asm');s=p.read_text().replace('World_CabinetPaletteOwner: equ $FFFF9FAE','World_CabinetPaletteOwner: equ $FFFF9FAE\nWorld_RoulettePaletteMask: equ $FFFF9FAD');s=s.replace('@done:rts\n\nWorld_Init:', '@done:bsr.w World_ResetPaletteMask\n rts\n\nWorld_Init:',1);s=s.replace(' move.w a0,(World_CurrentMachine).w\n bsr.w World_CameraBegin',' move.w a0,(World_CurrentMachine).w\n bsr.w World_ResetPaletteMask\n bsr.w World_CameraBegin',1);s=s.replace('World_AdvanceIndex:\n moveq #4,d3','World_AdvanceIndex:\n move.w (World_RouletteIndex).w,d0\n bset d0,(World_RoulettePaletteMask).w\n moveq #4,d3');s=s.replace(' bne.w @done\n dbf d3,@try\n@done:rts\nWorld_SlowClock:', ' bne.w @selected\n dbf d3,@try\n@selected:bclr d0,(World_RoulettePaletteMask).w\n@done:rts\nWorld_SlowClock:');at=s.index('World_CameraSavedLeft:');s=s[:at]+'''World_ResetPaletteMask:
 clr.b (World_RoulettePaletteMask).w
 lea (v_world_progress).w,a1
 moveq #0,d0
@each:cmpi.b #6,(a1)+
 bne.w @next
 bset d0,(World_RoulettePaletteMask).w
@next:addq.w #1,d0
 cmpi.w #5,d0
 bcs.w @each
 rts

'''+s[at:];p.write_text(s)
