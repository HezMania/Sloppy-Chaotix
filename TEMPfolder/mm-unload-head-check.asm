Hybrid32X equ 1
v_mm_motion equ $FFFF9F20
v_screenposx equ $FFFFF700
v_screenposy equ $FFFFF704
obX equ $10
obY equ $14
obMap equ $C
AA_Init equ $27238
Map_MMObjects equ $2B080
Mars_QueueMMObject equ $193E
DisplaySprite equ $1B030
MM_Delete equ $2A51E
 org $7F000
; Marina Madness original mechanics, S3K74-byte objects and resident32X art.
 include "32x/generated/mm-object-ids.asm"
MM_ShipX: equ v_mm_motion
MM_ShipY: equ v_mm_motion+2
MM_ShipX2: equ v_mm_motion+4
MM_ShipY2: equ v_mm_motion+6
MM_MovedRooms: equ v_mm_motion+8
MM_StageFlags: equ v_mm_motion+9
MM_RenderX: equ v_mm_motion+12
MM_RenderY: equ v_mm_motion+14
MM_SourceBoundsValid: equ v_mm_motion+$21
MM_SourceBounds: equ v_mm_motion+$22
MM_SourceCamera: equ v_mm_motion+$2A
MM_Init:
 jsr (AA_Init).l
 move.l #Map_MMObjects,obMap(a0)
 rts
MM_QueueStageSprite: macro
 if Hybrid32X
 jsr (Mars_QueueMMObject).l
 else
 jsr (DisplaySprite).l
 endc
 endm
MM_Display:
 MM_QueueStageSprite
 bra.w MM_Unload
MM_DisplayCurrent:
 MM_QueueStageSprite
 bra.w MM_UnloadCurrent
MM_DisplayOuter:
 MM_QueueStageSprite
 bra.w MM_UnloadOuter

; Original sub_8B1786/sub_89B844/CheckObjOnScreen use inclusive point
; rectangles, not the bitmap visible flag. Preserve their word arithmetic
; and clamping even at unsigned coordinate wrap.
MM_SetSpawnBounds:
 tst.b (MM_SourceBoundsValid).w
 beq.s @rebuild
 move.w (v_screenposx).w,d0
 swap d0
 move.w (v_screenposy).w,d0
 cmp.l (MM_SourceCamera).w,d0
 bne.s @rebuild
 movem.w (MM_SourceBounds).w,d1-d4
 rts
@rebuild:
 move.w (v_screenposx).w,(MM_SourceCamera).w
 move.w (v_screenposy).w,(MM_SourceCamera+2).w
 move.b #1,(MM_SourceBoundsValid).w
 move.w (v_screenposx).w,d1
 addi.w #160,d1
 move.w d1,d2
 addi.w #320,d2
 subi.w #320,d1
 bcc.s @left
 moveq #0,d1
@left:
 sub.w d1,d2
 move.w (v_screenposy).w,d3
 addi.w #112,d3
 move.w d3,d4
 addi.w #224,d4
 subi.w #224,d3
 bcc.s @top
 moveq #0,d3
@top:
 sub.w d3,d4
 movem.w d1-d4,(MM_SourceBounds).w
 rts
MM_Unload:
 bsr.w MM_SetSpawnBounds
 move.w $34(a0),d0
 sub.w d1,d0
 cmp.w d2,d0
 bhi.s MM_CheckCurrentPoint
 move.w $36(a0),d0
 sub.w d3,d0
 cmp.w d4,d0
 bls.s MM_KeepSourceObject
 bra.s MM_CheckCurrentPoint
MM_UnloadCurrent:
 bsr.w MM_SetSpawnBounds
 bra.s MM_CheckCurrentPoint
MM_UnloadOuter:
 bsr.w MM_SetSpawnBounds
 add.w d1,d2
 addi.w #160,d2
 subi.w #320,d1
 bcc.s @left
 moveq #0,d1
@left:
 sub.w d1,d2
 add.w d3,d4
 addi.w #112,d4
 subi.w #224,d3
 bcc.s @top
 moveq #0,d3
@top:
 sub.w d3,d4
MM_CheckCurrentPoint:
 move.w obX(a0),d0
 sub.w d1,d0
 cmp.w d2,d0
 bhi.w MM_Delete
 move.w obY(a0),d0
 sub.w d3,d0
 cmp.w d4,d0
 bhi.w MM_Delete
MM_KeepSourceObject:
 rts
MM_ShouldSpawnPlacement:
 ; a0 points at the six-byte editor placement. Preserve loader scan state.
 movem.l d1-d5,-(sp)
 bsr.w MM_SetSpawnBounds
 move.w (a0),d0
 sub.w d1,d0
 cmp.w d2,d0
 bhi.s @outside
 move.w 2(a0),d0
 andi.w #$1FFF,d0
 sub.w d3,d0
 cmp.w d4,d0
 bhi.s @outside
 moveq #0,d0
 bra.s @done
@outside:
 moveq #1,d0
@done:
 movem.l (sp)+,d1-d5
 rts
