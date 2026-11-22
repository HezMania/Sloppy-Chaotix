; ---------------------------------------------------------------------------
; Subroutine to	delete an object
; ---------------------------------------------------------------------------

; ||||||||||||||| S U B	R O U T	I N E |||||||||||||||||||||||||||||||||||||||


Delete_Current_Sprite:
DeleteObject:
		movea.l	a0,a1		; move object RAM address to (a1)

Delete_Referenced_Sprite:
DeleteChild:				; child objects are already in (a1)
		moveq	#0,d1
		moveq	#(object_size/4)-1,d0

	DelObj_Loop:
		move.l	d1,(a1)+	; clear	the object RAM
		dbf	d0,DelObj_Loop	; repeat for length of object RAM
		move.w d1,(a1)+
		rts	

; End of function DeleteObject