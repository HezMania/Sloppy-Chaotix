; S3K-style allocation using native code pointers and $4A-byte slots.
Create_New_Sprite:
FindFreeObj:
        lea (v_lvlobjspace).w,a1
        moveq #95,d0
@scan:
        tst.l (a1)
        beq.s @done
        lea object_size(a1),a1
        dbf d0,@scan
@done:
        rts

; Native S3K entry searches strictly after a0. Legacy entry includes a0.
Create_New_Sprite3:
        move.l a0,-(sp)
        lea object_size(a0),a0
        bsr.s FindNextFreeObj
        movea.l (sp)+,a0
        rts
FindNextFreeObj:
        movea.l a0,a1
        cmpa.w #v_objspace_end&$FFFF,a1
        bhs.s @full
        move.l #v_objspace_end&$FFFF,d0
        sub.w a0,d0
        divu.w #object_size,d0
        subq.w #1,d0
        bcs.s @full
@scan:
        tst.l (a1)
        beq.s @done
        lea object_size(a1),a1
        dbf d0,@scan
        rts
@full:
        moveq #-1,d0
@done:
        rts
