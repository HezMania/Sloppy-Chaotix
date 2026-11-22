obX equ $10
obY equ $14
obRender equ 4
v_screenposx equ $FFFFF700
v_screenposy equ $FFFFF704
MM_Delete equ $2A51E
 org $7F000
MM_Unload:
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
 move.w $34(a0),d0
 sub.w d1,d0
 cmp.w d2,d0
 bhi.s @current
 move.w $36(a0),d0
 sub.w d3,d0
 cmp.w d4,d0
 bls.s @keep
@current:
 move.w obX(a0),d0
 sub.w d1,d0
 cmp.w d2,d0
 bhi.s @delete
 move.w obY(a0),d0
 sub.w d3,d0
 cmp.w d4,d0
 bhi.s @delete
@keep:rts
@delete:jmp (MM_Delete).l
