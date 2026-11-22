; Original72x40 attraction pop scales190..256 use immutable bank-local UV views.
; Normal UI models retain the ordinary byte namespace and six-byte pose ABI.
Mars_WorldObjectModel:
        moveq #0,d2
        move.b obFrame(a0),d2
        beq.s @body
        cmpi.w #WORLD_Frame_Flash,d2
        beq.s @flash
        cmpi.w #WORLD_Frame_Panel32,d2
        beq.s @panel32
        cmpi.w #WORLD_Frame_Panel48,d2
        beq.s @panel48
        cmpi.w #WORLD_Frame_92_0,d2
        blo.s @ordinary
        cmpi.w #WORLD_Frame_93_2,d2
        bhi.s @ordinary
        move.w $3E(a0),d0
        beq.s @ordinary
        cmpi.w #256,d0
        bhs.s @ordinary
        subi.w #190,d0
        bpl.s @scaleReady
        moveq #0,d0
@scaleReady:
        lsr.w #1,d0
        subi.w #WORLD_Frame_92_0,d2
        lea WorldThumbnailOrder(pc),a1
        move.b (a1,d2.w),d2
        andi.w #$FF,d2
        mulu.w #34,d2
        add.w d0,d2
        ori.w #$C400,d2
        rts
@panel32:
        move.w #$C400+170,d2
        rts
@panel48:
        move.w #$C400+171,d2
        rts
@body:
        move.w $38(a0),d2
        andi.w #15,d2
        addi.w #$C400+174,d2
        rts
@flash:
        move.w #$C400+172,d2
        rts
@ordinary:
        lea WorldOverlayModelCodes(pc),a1
        moveq #0,d0
        move.b (a1,d2.w),d0
        cmpi.b #$FF,d0
        beq.s @back
        move.w d0,d2
        ori.w #$C400,d2
        rts
@back:
        ori.w #$8400,d2
        rts
WorldThumbnailOrder:
        dc.b 1,2,0,3,4
        even

WorldOverlayModelCodes:
        dc.b 255,205,206,255,255,255,255,255,255,255,255,255,255,255,255,255
        dc.b 255,255,255,255,255,255,255,201,202,203,204,255,255,255,255,255
        dc.b 255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255
        dc.b 190,191,192,193,255,255,255,255,255,255,255,255,255,255,255,255
        dc.b 255,194,195,196,197,198,199,200,255,255,255,255,255,255,255
        even
