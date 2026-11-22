from pathlib import Path
p=Path('_inc/World Objects.asm');s=p.read_text();s=s.replace('@update:\n tst.w $42(a0)\n bne.w @draw\n moveq #$24,d0','@update:\n cmpi.w #2816,obX(a0)\n bhs.w World_RouletteThumbnail\n tst.w $42(a0)\n bne.w @draw\n moveq #$24,d0',1);at=s.index('World_AttractionFrames:');s=s[:at]+r'''World_RouletteThumbnail:
 cmpi.w #3,$3A(a0)
 beq.w World_Display
 btst #6,(World_StageFlagsD).w
 beq.w World_Display
 move.w $38(a0),d0
 lea (v_world_progress).w,a1
 cmpi.b #6,(a1,d0.w)
 beq.w @completed
 tst.w $3A(a0)
 bne.w @bounce
 cmp.w (World_RouletteIndex).w,d0
 bne.w World_Display
 move.w #1,$3A(a0)
 move.w #-2,$34(a0)
 move.w #4,$32(a0)
@bounce:cmpi.w #1,$3A(a0)
 bne.w World_Display
 move.w $34(a0),d0
 add.w d0,$3E(a0)
 cmpi.w #$100,$3E(a0)
 bhs.w @reverse
 cmpi.w #$C0,$3E(a0)
 bhs.w World_Display
@reverse:neg.w $34(a0)
 subq.w #1,$32(a0)
 bne.w World_Display
 move.w #2,$3A(a0)
 bra.w World_Display
@completed:
 add.w d0,d0
 lea (World_CompletedMaps).l,a1
 move.w (a1,d0.w),d0
 moveq #0,d1
 bsr.w World_SetMD
 move.w #3,$3A(a0)
 bra.w World_Display
World_CompletedMaps:
 dc.w World_MD_9BE984,World_MD_9BE9AE,World_MD_9BE9D8
 dc.w World_MD_9BEA02,World_MD_9BEA2C
'''+s[at:];p.write_text(s)
