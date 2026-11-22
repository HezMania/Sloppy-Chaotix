; Sonic 2 Sound60, translated to S3K SMPS commands.
SpinRev_Header:
 smpsHeaderStartSong 2
 smpsHeaderVoice SpinRev_Voices
 smpsHeaderTempoSFX $01
 smpsHeaderChanSFX $01
 smpsHeaderSFXChannel cFM5, SpinRev_FM5,$FE,$00
SpinRev_FM5:
 smpsSpindashRev
 smpsSetvoice $00
 smpsModSet $00,$01,$20,$F6
 dc.b $C4,$16,smpsNoAttack
 smpsAlterNote $D0
 dc.b $D0,$18,smpsNoAttack
SpinRev_Loop:
 dc.b $04,smpsNoAttack
 smpsAlterVol $03
 smpsLoop $00,$10,SpinRev_Loop
 smpsStop
SpinRev_Voices:
; Original S2 operator order converted by the SMPS macros.
 smpsVcAlgorithm $04
 smpsVcFeedback $06
 smpsVcUnusedBits $00
 smpsVcDetune $00,$00,$00,$00
 smpsVcCoarseFreq $09,$03,$0C,$00
 smpsVcRateScale $02,$02,$02,$02
 smpsVcAttackRate $15,$0C,$0F,$1F
 smpsVcAmpMod $00,$00,$00,$00
 smpsVcDecayRate1 $00,$00,$00,$00
 smpsVcDecayRate2 $00,$00,$00,$00
 smpsVcDecayLevel $00,$00,$00,$00
 smpsVcReleaseRate $0F,$0F,$0F,$0F
 smpsVcTotalLevel $00,$1D,$00,$00
