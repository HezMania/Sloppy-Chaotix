; Only ordinary background/encounter music is replaced. One-up, drowning,
; stage-clear, title and game-over commands retain their normal priority.
Super_MusicOverride:
 tst.b (v_super_active).w
 beq.s @done
 cmpi.b #$81,d0
 blo.s @done
 cmpi.b #$87,d0
 bls.s @super
 cmpi.b #$89,d0
 beq.s @super
 cmpi.b #$8C,d0
 beq.s @super
 cmpi.b #$8D,d0
 beq.s @super
 cmpi.b #$94,d0
 blo.s @done
 cmpi.b #$9F,d0
 bls.s @super
 cmpi.b #$D4,d0
 blo.s @done
 cmpi.b #$D6,d0
 bhi.s @done
@super:
 move.w #$D7,d0
@done:rts

Super_MusicRestore:
 cmpi.b #id_Level,(v_gamemode).w
 bne.s @done
 tst.b (f_restart).w
 bne.s @done
 moveq #0,d0
 move.b (v_zone).w,d0
 lea (MusicList).l,a1
 move.b (a1,d0.w),d0
 cmpi.b #id_AA,(v_zone).w
 bne.s @world
 jsr (AA_GetMusic).l
@world:
 cmpi.b #id_WORLD,(v_zone).w
 bne.s @boss
 jsr (World_GetMusic).l
@boss:
 tst.b (v_egg_encounter).w
 beq.s @powerup
 jsr (CB_GetMusic).l
@powerup:
 tst.b (v_invinc).w
 beq.s @air
 move.w #bgm_Invincible,d0
@air:
 cmpi.w #12,(v_air).w
 bhs.s @play
 move.w #bgm_Drowning,d0
@play:
 jmp (PlaySound).l
@done:rts
