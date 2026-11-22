; Generated from artunc/Players/SonicSprite.png by tools/import_sonic_sprites.py
SonicDynPLC_internal:
        dc.w SonPLC_Null-SonicDynPLC_internal
        dc.w SonPLC_Stand-SonicDynPLC_internal
        dc.w SonPLC_Wait1-SonicDynPLC_internal
        dc.w SonPLC_Wait2-SonicDynPLC_internal
        dc.w SonPLC_Wait3-SonicDynPLC_internal
        dc.w SonPLC_LookUp-SonicDynPLC_internal
        dc.w SonPLC_Walk11-SonicDynPLC_internal
        dc.w SonPLC_Walk12-SonicDynPLC_internal
        dc.w SonPLC_Walk13-SonicDynPLC_internal
        dc.w SonPLC_Walk14-SonicDynPLC_internal
        dc.w SonPLC_Walk15-SonicDynPLC_internal
        dc.w SonPLC_Walk16-SonicDynPLC_internal
        dc.w SonPLC_Walk21-SonicDynPLC_internal
        dc.w SonPLC_Walk22-SonicDynPLC_internal
        dc.w SonPLC_Walk23-SonicDynPLC_internal
        dc.w SonPLC_Walk24-SonicDynPLC_internal
        dc.w SonPLC_Walk25-SonicDynPLC_internal
        dc.w SonPLC_Walk26-SonicDynPLC_internal
        dc.w SonPLC_Walk31-SonicDynPLC_internal
        dc.w SonPLC_Walk32-SonicDynPLC_internal
        dc.w SonPLC_Walk33-SonicDynPLC_internal
        dc.w SonPLC_Walk34-SonicDynPLC_internal
        dc.w SonPLC_Walk35-SonicDynPLC_internal
        dc.w SonPLC_Walk36-SonicDynPLC_internal
        dc.w SonPLC_Walk41-SonicDynPLC_internal
        dc.w SonPLC_Walk42-SonicDynPLC_internal
        dc.w SonPLC_Walk43-SonicDynPLC_internal
        dc.w SonPLC_Walk44-SonicDynPLC_internal
        dc.w SonPLC_Walk45-SonicDynPLC_internal
        dc.w SonPLC_Walk46-SonicDynPLC_internal
        dc.w SonPLC_Run11-SonicDynPLC_internal
        dc.w SonPLC_Run12-SonicDynPLC_internal
        dc.w SonPLC_Run13-SonicDynPLC_internal
        dc.w SonPLC_Run14-SonicDynPLC_internal
        dc.w SonPLC_Run21-SonicDynPLC_internal
        dc.w SonPLC_Run22-SonicDynPLC_internal
        dc.w SonPLC_Run23-SonicDynPLC_internal
        dc.w SonPLC_Run24-SonicDynPLC_internal
        dc.w SonPLC_Run31-SonicDynPLC_internal
        dc.w SonPLC_Run32-SonicDynPLC_internal
        dc.w SonPLC_Run33-SonicDynPLC_internal
        dc.w SonPLC_Run34-SonicDynPLC_internal
        dc.w SonPLC_Run41-SonicDynPLC_internal
        dc.w SonPLC_Run42-SonicDynPLC_internal
        dc.w SonPLC_Run43-SonicDynPLC_internal
        dc.w SonPLC_Run44-SonicDynPLC_internal
        dc.w SonPLC_Roll1-SonicDynPLC_internal
        dc.w SonPLC_Roll2-SonicDynPLC_internal
        dc.w SonPLC_Roll3-SonicDynPLC_internal
        dc.w SonPLC_Roll4-SonicDynPLC_internal
        dc.w SonPLC_Roll5-SonicDynPLC_internal
        dc.w SonPLC_Warp1-SonicDynPLC_internal
        dc.w SonPLC_Warp2-SonicDynPLC_internal
        dc.w SonPLC_Warp3-SonicDynPLC_internal
        dc.w SonPLC_Warp4-SonicDynPLC_internal
        dc.w SonPLC_Stop1-SonicDynPLC_internal
        dc.w SonPLC_Stop2-SonicDynPLC_internal
        dc.w SonPLC_Duck-SonicDynPLC_internal
        dc.w SonPLC_Balance1-SonicDynPLC_internal
        dc.w SonPLC_Balance2-SonicDynPLC_internal
        dc.w SonPLC_Float1-SonicDynPLC_internal
        dc.w SonPLC_Float2-SonicDynPLC_internal
        dc.w SonPLC_Float3-SonicDynPLC_internal
        dc.w SonPLC_Float4-SonicDynPLC_internal
        dc.w SonPLC_Spring-SonicDynPLC_internal
        dc.w SonPLC_Hang1-SonicDynPLC_internal
        dc.w SonPLC_Hang2-SonicDynPLC_internal
        dc.w SonPLC_Leap1-SonicDynPLC_internal
        dc.w SonPLC_Leap2-SonicDynPLC_internal
        dc.w SonPLC_Push1-SonicDynPLC_internal
        dc.w SonPLC_Push2-SonicDynPLC_internal
        dc.w SonPLC_Push3-SonicDynPLC_internal
        dc.w SonPLC_Push4-SonicDynPLC_internal
        dc.w SonPLC_Surf-SonicDynPLC_internal
        dc.w SonPLC_BubStand-SonicDynPLC_internal
        dc.w SonPLC_Burnt-SonicDynPLC_internal
        dc.w SonPLC_Drown-SonicDynPLC_internal
        dc.w SonPLC_Death-SonicDynPLC_internal
        dc.w SonPLC_Shrink1-SonicDynPLC_internal
        dc.w SonPLC_Shrink2-SonicDynPLC_internal
        dc.w SonPLC_Shrink3-SonicDynPLC_internal
        dc.w SonPLC_Shrink4-SonicDynPLC_internal
        dc.w SonPLC_Shrink5-SonicDynPLC_internal
        dc.w SonPLC_Float5-SonicDynPLC_internal
        dc.w SonPLC_Float6-SonicDynPLC_internal
        dc.w SonPLC_Injury-SonicDynPLC_internal
        dc.w SonPLC_GetAir-SonicDynPLC_internal
        dc.w SonPLC_WaterSlide-SonicDynPLC_internal
SonPLC_Null:
        dc.b $00
        even
SonPLC_Stand:
        dc.b $01,$F0,$00
        even
SonPLC_Wait1:
        dc.b $01,$E0,$10
        even
SonPLC_Wait2:
        dc.b $01,$E0,$1F
        even
SonPLC_Wait3:
        dc.b $01,$E0,$2E
        even
SonPLC_LookUp:
        dc.b $01,$E0,$3D
        even
SonPLC_Walk11:
        dc.b $02,$F0,$4C,$30,$5C
        even
SonPLC_Walk12:
        dc.b $02,$F0,$60,$10,$70
        even
SonPLC_Walk13:
        dc.b $01,$D0,$72
        even
SonPLC_Walk14:
        dc.b $02,$F0,$80,$20,$90
        even
SonPLC_Walk15:
        dc.b $01,$E0,$93
        even
SonPLC_Walk16:
        dc.b $02,$F0,$A2,$00,$B2
        even
SonPLC_Walk21:
        dc.b $02,$F0,$B3,$30,$C3
        even
SonPLC_Walk22:
        dc.b $02,$F0,$C7,$30,$D7
        even
SonPLC_Walk23:
        dc.b $02,$F0,$DB,$00,$EB
        even
SonPLC_Walk24:
        dc.b $02,$F0,$EC,$30,$FC
        even
SonPLC_Walk25:
        dc.b $02,$F1,$00,$11,$10
        even
SonPLC_Walk26:
        dc.b $02,$F1,$12,$01,$22
        even
SonPLC_Walk31:
        dc.b $02,$F1,$23,$31,$33
        even
SonPLC_Walk32:
        dc.b $02,$F1,$37,$11,$47
        even
SonPLC_Walk33:
        dc.b $01,$D1,$49
        even
SonPLC_Walk34:
        dc.b $02,$F1,$57,$21,$67
        even
SonPLC_Walk35:
        dc.b $01,$F1,$6A
        even
SonPLC_Walk36:
        dc.b $02,$F1,$7A,$01,$8A
        even
SonPLC_Walk41:
        dc.b $02,$F1,$8B,$31,$9B
        even
SonPLC_Walk42:
        dc.b $02,$F1,$9F,$31,$AF
        even
SonPLC_Walk43:
        dc.b $02,$F1,$B3,$01,$C3
        even
SonPLC_Walk44:
        dc.b $02,$F1,$C4,$31,$D4
        even
SonPLC_Walk45:
        dc.b $02,$F1,$D8,$11,$E8
        even
SonPLC_Walk46:
        dc.b $02,$F1,$EA,$01,$FA
        even
SonPLC_Run11:
        dc.b $02,$F1,$FB,$12,$0B
        even
SonPLC_Run12:
        dc.b $02,$F2,$0D,$02,$1D
        even
SonPLC_Run13:
        dc.b $02,$F2,$1E,$12,$2E
        even
SonPLC_Run14:
        dc.b $02,$F2,$30,$02,$40
        even
SonPLC_Run21:
        dc.b $02,$F2,$41,$32,$51
        even
SonPLC_Run22:
        dc.b $02,$F2,$55,$22,$65
        even
SonPLC_Run23:
        dc.b $02,$F2,$68,$22,$78
        even
SonPLC_Run24:
        dc.b $02,$F2,$7B,$22,$8B
        even
SonPLC_Run31:
        dc.b $02,$F2,$8E,$12,$9E
        even
SonPLC_Run32:
        dc.b $02,$F2,$A0,$02,$B0
        even
SonPLC_Run33:
        dc.b $02,$F2,$B1,$12,$C1
        even
SonPLC_Run34:
        dc.b $02,$F2,$C3,$02,$D3
        even
SonPLC_Run41:
        dc.b $02,$F2,$D4,$32,$E4
        even
SonPLC_Run42:
        dc.b $02,$F2,$E8,$22,$F8
        even
SonPLC_Run43:
        dc.b $02,$F2,$FB,$23,$0B
        even
SonPLC_Run44:
        dc.b $02,$F3,$0E,$23,$1E
        even
SonPLC_Roll1:
        dc.b $01,$E3,$21
        even
SonPLC_Roll2:
        dc.b $01,$E3,$30
        even
SonPLC_Roll3:
        dc.b $01,$E3,$3F
        even
SonPLC_Roll4:
        dc.b $01,$E3,$4E
        even
SonPLC_Roll5:
        dc.b $01,$F3,$5D
        even
SonPLC_Warp1:
        dc.b $01,$E3,$6D
        even
SonPLC_Warp2:
        dc.b $01,$D3,$7C
        even
SonPLC_Warp3:
        dc.b $01,$E3,$8A
        even
SonPLC_Warp4:
        dc.b $01,$D3,$99
        even
SonPLC_Stop1:
        dc.b $02,$F3,$A7,$03,$B7
        even
SonPLC_Stop2:
        dc.b $02,$F3,$B8,$03,$C8
        even
SonPLC_Duck:
        dc.b $01,$D3,$C9
        even
SonPLC_Balance1:
        dc.b $02,$F3,$D7,$43,$E7
        even
SonPLC_Balance2:
        dc.b $02,$F3,$EC,$03,$FC
        even
SonPLC_Float1:
        dc.b $01,$E3,$FD
        even
SonPLC_Float2:
        dc.b $01,$E4,$0C
        even
SonPLC_Float3:
        dc.b $01,$C4,$1B
        even
SonPLC_Float4:
        dc.b $01,$E4,$28
        even
SonPLC_Spring:
        dc.b $01,$E4,$37
        even
SonPLC_Hang1:
        dc.b $02,$F4,$46,$14,$56
        even
SonPLC_Hang2:
        dc.b $02,$F4,$58,$14,$68
        even
SonPLC_Leap1:
        dc.b $02,$F4,$6A,$24,$7A
        even
SonPLC_Leap2:
        dc.b $02,$F4,$7D,$34,$8D
        even
SonPLC_Push1:
        dc.b $02,$F4,$91,$04,$A1
        even
SonPLC_Push2:
        dc.b $01,$E4,$A2
        even
SonPLC_Push3:
        dc.b $02,$F4,$B1,$04,$C1
        even
SonPLC_Push4:
        dc.b $01,$D4,$C2
        even
SonPLC_Surf:
        dc.b $02,$F4,$D0,$14,$E0
        even
SonPLC_BubStand:
        dc.b $01,$D4,$E2
        even
SonPLC_Burnt:
        dc.b $02,$F4,$F0,$35,$00
        even
SonPLC_Drown:
        dc.b $02,$F5,$04,$35,$14
        even
SonPLC_Death:
        dc.b $02,$F5,$18,$45,$28
        even
SonPLC_Shrink1:
        dc.b $02,$F5,$2D,$25,$3D
        even
SonPLC_Shrink2:
        dc.b $02,$F5,$40,$05,$50
        even
SonPLC_Shrink3:
        dc.b $01,$A5,$51
        even
SonPLC_Shrink4:
        dc.b $01,$55,$5C
        even
SonPLC_Shrink5:
        dc.b $01,$15,$62
        even
SonPLC_Float5:
        dc.b $01,$E5,$64
        even
SonPLC_Float6:
        dc.b $01,$C5,$73
        even
SonPLC_Injury:
        dc.b $02,$F5,$80,$15,$90
        even
SonPLC_GetAir:
        dc.b $02,$F5,$92,$25,$A2
        even
SonPLC_WaterSlide:
        dc.b $02,$F5,$A5,$05,$B5
        even
