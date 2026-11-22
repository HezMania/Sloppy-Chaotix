; Encounter selector uses the existing transition-persistent v_egg_encounter.
; 1=MM,2=BBZ,3=SSZ,4=AA,5=CTTZ,6=selector,7=Kai.
CB_GetMusic:
        moveq #0,d0
        move.b (v_egg_encounter).w,d0
        subq.w #1,d0
        cmpi.w #6,d0
        bhi.s @fallback
        lea CB_MusicCommands(pc),a1
        move.b (a1,d0.w),d0
        andi.w #$FF,d0
        rts
@fallback:
        move.w #bgm_EggBarrier,d0
        rts
CB_MusicCommands: dc.b $9C,$9D,$9E,$9F,$D4,$98,$D5
        even

; Original Chaotix PlayMusic command IDs are one-based, distinct from the
; native engine's external sound commands. Never forward them unconverted.
CB_PlayMusic:
        andi.w #$FF,d0
        cmpi.w #$29,d0
        bhi.s @current
        lea CB_OriginalMusicMap(pc),a1
        move.b (a1,d0.w),d0
        bne.s @play
@current:
        bsr.w CB_GetMusic
@play:
        jmp (PlaySound).l
CB_OriginalMusicMap:
        dc.b $00,$8D,$8B,$84,$89,$83,$86,$85
        dc.b $00,$94,$95,$96,$97,$00,$00,$00
        dc.b $00,$00,$87,$9A,$00,$D4,$9E,$9C
        dc.b $9D,$9F,$00,$98,$D6,$9B,$00,$8E
        dc.b $00,$00,$8E,$00,$D5,$00,$00,$00
        dc.b $00,$99
        even
