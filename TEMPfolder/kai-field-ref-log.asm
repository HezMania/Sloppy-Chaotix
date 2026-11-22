; Diagnostic capture replaces only reference ModeB polygon raster call.
 org $060045E8
 mov.l #KFCursor,r0
 mov.l @r0,r2
 mov.l #$0603EC80,r3
 cmp/hs r3,r2
 bf KFNoWrap
 mov.l #$0603E000,r2
KFNoWrap:
 add #-1,r1
 mov #5,r3
KFLog:
 mov.l @r1+,r4
 mov.l r4,@r2
 add #4,r2
 dt r3
 bf KFLog
 mov.l r2,@r0
 rts
 nop
 lits
KFCursor: dc.l $0603E000
