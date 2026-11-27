; Standalone encounter entry APIs. Bounds/start resources are independent of
; ordinary stage starts; callers enter only for a validated selector 1..7.
CB_GetBounds:
        moveq #0,d0
        move.b (v_egg_encounter).w,d0
        subq.w #1,d0
        add.w d0,d0
        add.w d0,d0
        lea CB_BoundsTable(pc),a0
        movea.l (a0,d0.w),a0
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
        rts
CB_GetStart:
        moveq #0,d0
        move.b (v_egg_encounter).w,d0
        subq.w #1,d0
        add.w d0,d0
        add.w d0,d0
        lea CB_StartTable(pc),a1
        movea.l (a1,d0.w),a1
        if Hybrid32X
        jsr (Mars_MapA1).l
        endc
        rts
CB_GetObjectList:
        moveq #0,d0
        move.b (v_egg_encounter).w,d0
        subq.w #1,d0
        add.w d0,d0
        add.w d0,d0
        lea CB_ObjectListTable(pc),a0
        movea.l (a0,d0.w),a0
        rts
CB_BoundsTable:
        dc.l EB_Bounds,CB_BBZ_Bounds,CB_SSZ_Bounds,CB_AA_Bounds
        dc.l CB_CTTZ_Bounds,CB_Selector_Bounds,CB_Kai_Bounds
CB_StartTable:
        dc.l EB_Start,CB_BBZ_Start,CB_SSZ_Start,CB_AA_Start
        dc.l CB_CTTZ_Start,CB_Selector_Start,CB_Kai_Start
CB_ObjectListTable:
        dc.l EB_ObjectList,CB_BBZ_ObjectList,CB_SSZ_ObjectList,CB_AA_ObjectList
        dc.l CB_CTTZ_ObjectList,CB_Selector_ObjectList,CB_Kai_ObjectList

; Original stage-5 invisible triggers, not inferred room coordinates:
; BBZ ($EA0,$400), subtype $AC -> sub_8A6D18 subtracts($A0,$50).
; Its intro loc_8AD5B2 extends the camera's bottom limit by $80.
; AA ($E80,$230), subtype $A8 -> sub_8A6C6A subtracts($A0,$80).
; The same rule yields MM's existing ($EC0,$30) from ($F60,$B0).
CB_BBZ_Bounds: dc.w 4,$E00,$E00,$3B0,$430,$60
CB_BBZ_Start: dc.w $EA0,$400
CB_AA_Bounds: dc.w 4,$DE0,$DE0,$1B0,$1B0,$60
CB_AA_Start: dc.w $E80,$230
; Retail sub_8A7DA4 passes BC as feet Y to sub_8B4B5E, which subtracts
; the player's standing radius. Native start records use center Y.
CB_Selector_Bounds: dc.w 4,$B00,$B00,0,0,$60
CB_Selector_Start: dc.w $B38,$BC-$13

; Native runtime type remains the existing formerly-unused BossSpikeball ID.
; Root initialization reads v_egg_encounter to choose the original controller.
CB_BBZ_ObjectList: dc.w $EE0,$3B4
        dc.b id_EggBarrier,0
        dc.w $FFFF
CB_SSZ_ObjectList: dc.w $110,$130
        dc.b id_EggBarrier,0
        dc.w $FFFF
CB_AA_ObjectList: dc.w $E80,$200
        dc.b id_EggBarrier,0
        dc.w $FFFF
CB_CTTZ_ObjectList: dc.w $140,$100
        dc.b id_EggBarrier,0
        dc.w $FFFF
CB_Selector_ObjectList: dc.w $BA0,$8A
        dc.b id_EggBarrier,0
        dc.w $FFFF
; The invisible owner must enter through the native placement frontier at the
; main-fight start; source initialization positions its independent parts.
CB_Kai_ObjectList: dc.w $200,$2D0
        dc.b id_EggBarrier,0
        dc.w $FFFF
