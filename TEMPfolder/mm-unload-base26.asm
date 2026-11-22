obX equ $10
obY equ $14
obRender equ 4
v_screenposx equ $FFFFF700
v_screenposy equ $FFFFF704
MM_Delete equ $2A51E
 org $7F000
MM_Unload:
 move.w $34(a0),d0
 sub.w (v_screenposx).w,d0
 addi.w #256,d0
 cmpi.w #1024,d0
 bhs.s @outside
 move.w $36(a0),d0
 sub.w (v_screenposy).w,d0
 addi.w #384,d0
 cmpi.w #992,d0
 blo.s @keep
@outside:
 ; Flying enemies retain their original spawn anchor until both positions
 ; are offscreen. Owned children use a queue-only lifetime below.
 tst.b obRender(a0)
 bpl.w @delete
@keep:
 rts
@delete: jmp (MM_Delete).l
