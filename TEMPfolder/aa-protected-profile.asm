 org $3F8000
 tst.w $34(a1)
 bne.s protected
 tst.b ($FFFFFE2D).w
 bne.s protected
 dc.b $30,$29,$00,$10,$90,$68,$00,$10
 jmp ($28738).l
protected:
 moveq #-1,d0
 rts
