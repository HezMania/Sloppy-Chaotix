; Generated local original World score; S1/S2 DAC drums.
WorldWalkin_Header:
	smpsHeaderStartSong 3
	smpsHeaderVoice     WorldWalkin_Voices
	smpsHeaderChan      $06, $03
	smpsHeaderTempo     $01, $35
	smpsHeaderDAC       WorldWalkin_DAC
	smpsHeaderFM        WorldWalkin_FM1, $00, $0E
	smpsHeaderFM        WorldWalkin_FM2, $00, $0F
	smpsHeaderFM        WorldWalkin_FM3, $0C, $11
	smpsHeaderFM        WorldWalkin_FM4, $0C, $11
	smpsHeaderFM        WorldWalkin_FM5, $00, $11
	smpsHeaderPSG       WorldWalkin_PSG1, $F4, $05, $00, $36
	smpsHeaderPSG       WorldWalkin_PSG2, $F4, $05, $00, $36
	smpsHeaderPSG       WorldWalkin_PSG3, $23, $02, $00, $31

WorldWalkin_FM1:
	smpsFMvoice         $00
	dc.b	nRst, $18
	smpsModSet          $03, $01, $F6, $00
	dc.b	nG1
	smpsModSet          $00, $00, $00, $00

WorldWalkin_Jump1:
	smpsCall            WorldWalkin_Call1
	smpsCall            WorldWalkin_Call1
	smpsAlterPitch      $FE
	smpsCall            WorldWalkin_Call1
	smpsAlterPitch      $02
	smpsCall            WorldWalkin_Call1
	smpsJump            WorldWalkin_Jump1

WorldWalkin_Call1:
	dc.b	nG1, $0C, nRst, nG1, nRst, $08, nG1, $0C
	dc.b	nF1, $04, nG1, $0C, nBb1, nF1, nG1, $0C
	dc.b	nG2, $06, nRst, nG1, $0C, nRst, $08, nG1
	dc.b	$0C, nF1, $04, nG1, $0C, nBb1, nF1
	smpsReturn

WorldWalkin_FM2:
	smpsFMvoice         $01

WorldWalkin_Jump4:
	dc.b	nRst, $30

WorldWalkin_Jump2:
	smpsCall            WorldWalkin_Call2
	dc.b	nRst, $0C
	smpsJump            WorldWalkin_Jump2

WorldWalkin_Call3:
	dc.b	nF3, $0C, nRst, nG3, nRst, nBb3, $03, smpsNoAttack
	dc.b	nB3, $11, nG3, $04, nRst, $0C
	smpsReturn

WorldWalkin_Call2:
	smpsCall            WorldWalkin_Call3
	dc.b	nC4, $0C, smpsNoAttack, $08, nRst, $04, nC4, $08
	dc.b	nRst, $04, nC4, $08, nRst, $04, nD4, $08
	dc.b	nRst, $04, nC4, $08, nB3, $04, nRst, $08
	dc.b	nG3, $18, nRst, $04
	smpsCall            WorldWalkin_Call3
	dc.b	nF4, $0C, smpsNoAttack, $08, nRst, $04, nG4, $08
	dc.b	nRst, $04, nF4, $08, nE4, $04, nRst, $08
	dc.b	nD4, $34, nRst, $0C, nBb3, $03, smpsNoAttack, nC4
	dc.b	$15, nA3, $08, nRst, $04, nBb3, $03, smpsNoAttack
	dc.b	nC4, $11, nD4, $04, nRst, $0C, nEb4, $0C
	dc.b	smpsNoAttack, $08, nRst, $04, nD4, $08, nRst, $04
	dc.b	nEb4, $08, nD4, $04, nRst, $08, nC4, $0C
	dc.b	nRst, $04, nA3, $08, nRst, $04, nBb3, $0C
	dc.b	nB3, $08, nRst, $04, nC4, $0C, nRst, nG3
	dc.b	nRst, nA3, $03, smpsNoAttack, nBb3, $11, nG3, $04
	dc.b	nRst, $0C, nF3, smpsNoAttack, $08, nRst, $04, nG3
	dc.b	$48
	smpsReturn

WorldWalkin_FM3:
	smpsFMvoice         $02
	smpsPan             panLeft, $00
	dc.b	nRst, $30

WorldWalkin_Jump3:
	smpsCall            WorldWalkin_Call4
	dc.b	nRst, $18
	smpsCall            WorldWalkin_Call4
	dc.b	nRst, $08, nF3, $04, nFs3, $08, nG3, $04
	dc.b	nRst, $18, nEb3, $08, nF3, $04, nRst, $08
	dc.b	nC3, $04, nRst, $2C, nF3, $04, smpsNoAttack, $08
	dc.b	nEb3, $04, nF3, $08, nRst, $04, nF3, $08
	dc.b	nRst, $04, nEb3, $08, nRst, $04, nD3, $08
	dc.b	nEb3, $04, nRst, $08, nC3, $04, nRst, $08
	dc.b	nF3, $04, nFs3, $08, nG3, $04, nRst, $18
	dc.b	nBb3, $08, nC4, $04, nRst, $08, nG3, $04
	dc.b	nRst, $0C, nD4, $08, nRst, $0C, nD4, $04
	dc.b	nRst, $0C, nRst, $08, nFs3, $04, nG3, $08
	dc.b	nRst, $04, nF3, $08, nRst, $04, nD3, $08
	dc.b	nRst, $04, nC3, $08, nRst, $0C, nG2, nF3
	dc.b	$04, nFs3, $08, nG3, $04
	smpsJump            WorldWalkin_Jump3

WorldWalkin_Call4:
	dc.b	nRst, $18, nBb3, $08, nC4, $04, nRst, $08
	dc.b	nG3, $04, nRst, $2C, nF3, $04, smpsNoAttack, $08
	dc.b	nRst, $04, nF3, $08, nRst, $04, nG3, $08
	dc.b	nRst, $04, nD3, $08, nRst, $04, nG3, $08
	dc.b	nFs3, $04, nF3, $08, nG3, $04
	smpsReturn

WorldWalkin_FM4:
	smpsFMvoice         $02
	smpsPan             panRight, $00
	dc.b	nRst, $30

WorldWalkin_Loop1:
	dc.b	nRst, $18, nF3, $08, nRst, $0C, nF3, $04
	dc.b	nRst, $2C, nD3, $04, smpsNoAttack, $08, nD3, $04
	dc.b	$08, nRst, $04, nBb2, $08, nRst, $04, nBb2
	dc.b	$08, nRst, $04, nD3, $08, nRst, $0C, nD3
	dc.b	$04, nRst, $18
	smpsLoop            $00, $02, WorldWalkin_Loop1
	dc.b	nRst, $18, nA2, $08, nRst, $0C, nA2, $04
	dc.b	nRst, $2C, nA2, $04, smpsNoAttack, $08, nA2, $04
	dc.b	nRst, $0C, nA2, $08, nRst, $04, nA2, $08
	dc.b	nRst, $04, nA2, $08, $04, nRst, $08, nA2
	dc.b	$04, nRst, $18, nRst, $18, nF3, $08, nRst
	dc.b	$0C, nF3, $04, nRst, $0C, nF3, $08, nRst
	dc.b	$0C, nF3, $04, nRst, $0C, nRst, $08, nD3
	dc.b	$0C, nRst, $04, nBb2, $08, nRst, $04, nBb2
	dc.b	$08, nRst, $04, nF2, $08, $04, nRst, $08
	dc.b	nD2, $0C, nRst, $10
	smpsJump            WorldWalkin_Loop1

	; Unused data
	smpsStop

WorldWalkin_FM5:
	smpsFMvoice         $03
	dc.b	nRst, $30

WorldWalkin_Loop2:
	smpsCall            WorldWalkin_Call5
	smpsLoop            $00, $04, WorldWalkin_Loop2
	smpsCall            WorldWalkin_Call6
	smpsCall            WorldWalkin_Call6
	smpsCall            WorldWalkin_Call5
	smpsCall            WorldWalkin_Call5
	smpsJump            WorldWalkin_Loop2

WorldWalkin_Call5:
	dc.b	nRst, $0C, nF3, nG3, nBb3, nF3, $08, nG3
	dc.b	$0C, nBb3, nF3, $04, nG3, $0C
	smpsReturn

WorldWalkin_Call6:
	dc.b	nRst, $0C, nEb3, nF3, nA3, nEb3, $08, nF3
	dc.b	$0C, nA3, nEb3, $04, nF3, $0C
	smpsReturn

WorldWalkin_FM6:
	smpsFMvoice         $01
	smpsPan             panRight, $00
	smpsModSet          $05, $01, $04, $05
	dc.b	nRst, $08
	smpsJump            WorldWalkin_Jump4

WorldWalkin_Jump6:
	; Unused data
	smpsJump            WorldWalkin_Jump6

WorldWalkin_PSG1:
	smpsPSGvoice        $36
	dc.b	nRst, $30

WorldWalkin_Loop3:
	smpsCall            WorldWalkin_Call7
	smpsLoop            $01, $04, WorldWalkin_Loop3
	smpsCall            WorldWalkin_Call8
	smpsCall            WorldWalkin_Call8
	smpsCall            WorldWalkin_Call7
	smpsCall            WorldWalkin_Call7
	smpsJump            WorldWalkin_Loop3

WorldWalkin_Call7:
	dc.b	nBb3, $04, nRst, nF4
	smpsLoop            $00, $08, WorldWalkin_Call7
	smpsReturn

WorldWalkin_Call8:
	dc.b	nA3, $04, nRst, nEb4
	smpsLoop            $00, $08, WorldWalkin_Call8
	smpsReturn

WorldWalkin_PSG2:
	smpsPSGvoice        $36
	dc.b	nRst, $30

WorldWalkin_Loop4:
	smpsCall            WorldWalkin_Call9
	smpsLoop            $01, $04, WorldWalkin_Loop4
	smpsAlterPitch      $FE
	smpsCall            WorldWalkin_Call9
	smpsCall            WorldWalkin_Call9
	smpsAlterPitch      $02
	smpsCall            WorldWalkin_Call9
	smpsCall            WorldWalkin_Call9
	smpsJump            WorldWalkin_Loop4

WorldWalkin_Call9:
	dc.b	nG3, $04, nRst, nD4
	smpsLoop            $00, $08, WorldWalkin_Call9
	smpsReturn

WorldWalkin_PSG3:
	smpsPSGform         $E7
	dc.b	nRst, $30

WorldWalkin_Loop5:
	smpsPSGvoice        $31
	dc.b	nC4, $0C, $0C, $0C, $0C, $0C, $0C, $0C
	dc.b	$08, $04, nC4, $0C, $0C, $0C, $0C, $0C
	dc.b	$0C, $08, $04
	smpsPSGvoice        $33
	dc.b	$0C
	smpsLoop            $00, $04, WorldWalkin_Loop5
	smpsJump            WorldWalkin_Loop5

WorldWalkin_DAC:
        smpsCall WorldWalkin_DACPattern0
        smpsCall WorldWalkin_DACPattern1
WorldWalkin_DACLoop:
        smpsCall WorldWalkin_DACPattern2
        smpsCall WorldWalkin_DACPattern3
        smpsCall WorldWalkin_DACPattern4
        smpsCall WorldWalkin_DACPattern3
        smpsCall WorldWalkin_DACPattern2
        smpsCall WorldWalkin_DACPattern3
        smpsCall WorldWalkin_DACPattern4
        smpsCall WorldWalkin_DACPattern3
        smpsJump WorldWalkin_DACLoop
WorldWalkin_DACPattern0:
        dc.b dS2Kick,$0C
        dc.b dS2Snare,$0C
        dc.b dS2Snare,$0C
        dc.b dS2Snare,$08
        dc.b dS2Snare,$04
        dc.b dS2Kick,$18
        dc.b dS2Snare,$18
        smpsReturn
WorldWalkin_DACPattern1:
        dc.b dS2Kick,$18
        dc.b dS2Snare,$14
        dc.b dS2Snare,$04
        smpsReturn
WorldWalkin_DACPattern2:
        dc.b dS2Kick,$18
        dc.b dS2Snare,$18
        dc.b dS2Kick,$18
        dc.b dS2Snare,$08
        dc.b dS2Snare,$04
        dc.b dS2Snare,$0C
        smpsReturn
WorldWalkin_DACPattern3:
        dc.b dS2Kick,$18
        dc.b dS2Snare,$18
        dc.b dS2Kick,$18
        dc.b dS2Snare,$14
        dc.b dS2Snare,$04
        smpsReturn
WorldWalkin_DACPattern4:
        dc.b dS2Kick,$18
        dc.b dS2Snare,$18
        dc.b dS2Kick,$18
        dc.b dS2Snare,$08
        dc.b dS2Snare,$04
        dc.b dS2Snare,$08
        dc.b dS2Snare,$04
        smpsReturn
WorldWalkin_Voices:
	; Voice $00
	; $4B
	; $12, $11, $04, $03,	$3F, $9F, $9F, $9F
	; $02, $0C, $13, $07,	$12, $0A, $0B, $0A
	; $0F, $3F, $8F, $8F,	$1B, $0F, $15, $80
	smpsVcAlgorithm     $03
	smpsVcFeedback      $01
	smpsVcUnusedBits    $01
	smpsVcDetune        $00, $00, $01, $01
	smpsVcCoarseFreq    $03, $04, $01, $02
	smpsVcRateScale     $02, $02, $02, $00
	smpsVcAttackRate    $1F, $1F, $1F, $3F
	smpsVcAmpMod        $00, $00, $00, $00
	smpsVcDecayRate1    $07, $13, $0C, $02
	smpsVcDecayRate2    $0A, $0B, $0A, $12
	smpsVcDecayLevel    $08, $08, $03, $00
	smpsVcReleaseRate   $0F, $0F, $0F, $0F
	smpsVcTotalLevel    $80, $15, $0F, $1B

	; Voice $01
	; $38
	; $58, $54, $31, $31,	$1A, $1A, $14, $13
	; $00, $00, $00, $00,	$00, $00, $00, $00
	; $0F, $0F, $0F, $0F,	$1C, $26, $20, $80
	smpsVcAlgorithm     $00
	smpsVcFeedback      $07
	smpsVcUnusedBits    $00
	smpsVcDetune        $03, $03, $05, $05
	smpsVcCoarseFreq    $01, $01, $04, $08
	smpsVcRateScale     $00, $00, $00, $00
	smpsVcAttackRate    $13, $14, $1A, $1A
	smpsVcAmpMod        $00, $00, $00, $00
	smpsVcDecayRate1    $00, $00, $00, $00
	smpsVcDecayRate2    $00, $00, $00, $00
	smpsVcDecayLevel    $00, $00, $00, $00
	smpsVcReleaseRate   $0F, $0F, $0F, $0F
	smpsVcTotalLevel    $80, $20, $26, $1C

	; Voice $02
	; $97
	; $66, $31, $50, $22,	$1C, $98, $1F, $1F
	; $12, $0F, $06, $0C,	$00, $1A, $10, $04
	; $0F, $FF, $FF, $FF,	$80, $80, $80, $80
	smpsVcAlgorithm     $07
	smpsVcFeedback      $02
	smpsVcUnusedBits    $02
	smpsVcDetune        $02, $05, $03, $06
	smpsVcCoarseFreq    $02, $00, $01, $06
	smpsVcRateScale     $00, $00, $02, $00
	smpsVcAttackRate    $1F, $1F, $18, $1C
	smpsVcAmpMod        $00, $00, $00, $00
	smpsVcDecayRate1    $0C, $06, $0F, $12
	smpsVcDecayRate2    $04, $10, $1A, $00
	smpsVcDecayLevel    $0F, $0F, $0F, $00
	smpsVcReleaseRate   $0F, $0F, $0F, $0F
	smpsVcTotalLevel    $80, $80, $80, $80

	; Voice $03
	; $3B
	; $32, $36, $31, $04,	$DF, $1F, $1F, $DF
	; $0D, $0D, $02, $09,	$0E, $0A, $14, $F0
	; $FF, $0F, $4F, $FF,	$28, $18, $0F, $80
	smpsVcAlgorithm     $03
	smpsVcFeedback      $07
	smpsVcUnusedBits    $00
	smpsVcDetune        $00, $03, $03, $03
	smpsVcCoarseFreq    $04, $01, $06, $02
	smpsVcRateScale     $03, $00, $00, $03
	smpsVcAttackRate    $1F, $1F, $1F, $1F
	smpsVcAmpMod        $00, $00, $00, $00
	smpsVcDecayRate1    $09, $02, $0D, $0D
	smpsVcDecayRate2    $F0, $14, $0A, $0E
	smpsVcDecayLevel    $0F, $04, $00, $0F
	smpsVcReleaseRate   $0F, $0F, $0F, $0F
	smpsVcTotalLevel    $80, $0F, $18, $28
