; Sonic 2 Sound3C, translated to S3K SMPS commands.
SpinRelease_Header:
 smpsHeaderStartSong 2
 smpsHeaderVoice SpinRelease_Voices
 smpsHeaderTempoSFX $01
 smpsHeaderChanSFX $02
 smpsHeaderSFXChannel cFM5, SpinRelease_FM5,$90,$00
 smpsHeaderSFXChannel cPSG3, SpinRelease_PSG3,$00,$00
SpinRelease_FM5:
 smpsSetvoice $00
 smpsModSet $01,$01,$C5,$1A
 dc.b $CD,$07
 smpsStop
SpinRelease_PSG3:
 smpsPSGvoice $07
 dc.b nRst,$07
 smpsModSet $01,$02,$05,$FF
 smpsPSGform $E7
 dc.b $BB,$4F
 smpsStop
SpinRelease_Voices:
; Original S2 operator order converted by the SMPS macros.
 smpsVcAlgorithm $05
 smpsVcFeedback $07
 smpsVcUnusedBits $03
 smpsVcDetune $00,$00,$00,$00
 smpsVcCoarseFreq $00,$00,$03,$09
 smpsVcRateScale $00,$00,$00,$00
 smpsVcAttackRate $1F,$1F,$1F,$1F
 smpsVcAmpMod $00,$00,$00,$00
 smpsVcDecayRate1 $0C,$0C,$0C,$10
 smpsVcDecayRate2 $05,$10,$1F,$0B
 smpsVcDecayLevel $02,$04,$02,$01
 smpsVcReleaseRate $0F,$0F,$0F,$0F
 smpsVcTotalLevel $0E,$12,$04,$09
