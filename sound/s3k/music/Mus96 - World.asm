; Generated local original World score; S1/S2 DAC drums.
WorldEveningStar_Header:
	smpsHeaderStartSong 3
	smpsHeaderVoice     WorldEveningStar_Voices
	smpsHeaderChan      $06, $03
	smpsHeaderTempo     $01, $46
	smpsHeaderDAC       WorldEveningStar_DAC
	smpsHeaderFM        WorldEveningStar_FM1, $00, $0A
	smpsHeaderFM        WorldEveningStar_FM2, $00, $10
	smpsHeaderFM        WorldEveningStar_FM3, $00, $10
	smpsHeaderFM        WorldEveningStar_FM4, $00, $10
	smpsHeaderFM        WorldEveningStar_FM5, $00, $13
	smpsHeaderPSG       WorldEveningStar_PSG1, $F4, $01, $00, $36
	smpsHeaderPSG       WorldEveningStar_PSG2, $F4, $02, $00, $36
	smpsHeaderPSG       WorldEveningStar_PSG3, $23, $02, $00, $31

WorldEveningStar_FM1:
	smpsFMvoice         $00
	dc.b	nEb2, $60, nD2, $60, nG1, $60, smpsNoAttack, $30
	dc.b	nG1, $08, nG2, $0C, nG1, $04, nBb1, $08
	dc.b	nA1, $04, nG1, $08, nF1, $04

WorldEveningStar_Loop1:
	smpsCall            WorldEveningStar_Call1
	dc.b	nRst, $0C, nG2, nRst, $08, nC2, $04, nD2
	dc.b	$08, nF2, $04, nG1, $04, nF1, nG1, nG2
	dc.b	$08, nG1, $04, nRst, $08, nG2, $04, nRst
	dc.b	$0C, nRst, $18, nRst, $08, nG1, $04, nG2
	dc.b	$08, nF2, $04
	smpsCall            WorldEveningStar_Call1
	dc.b	nRst, $0C, nG2, $08, nRst, $04, nRst, $08
	dc.b	nG2, $0C, $04, nG1, $08, nG2, $0C, $04
	dc.b	nA1, $08, nA2, $0C, $04, nBb1, $08, nBb2
	dc.b	$0C, $04, nC2, $08, nC3, $0C, $04
	smpsLoop            $00, $02, WorldEveningStar_Loop1
	smpsJump            WorldEveningStar_Loop1

WorldEveningStar_Call1:
	dc.b	nEb2, $04, nD2, nEb2, nEb3, $08, nEb2, $04
	dc.b	nRst, $08, nEb2, $04, nRst, $0C, nRst, $0C
	dc.b	nEb2, nRst, $08, nD2, $04, nEb2, $08, nF2
	dc.b	$04, nD2, $04, nC2, nD2, nD3, $08, nD2
	dc.b	$04, nRst, $18, nRst, $0C, nD2, nRst, $08
	dc.b	nC2, $04, nD2, $08, nF2, $04, nG1, $04
	dc.b	nF1, nG1, nG2, $08, nG1, $04, nRst, $08
	dc.b	nG2, $04, nRst, $0C
	smpsReturn

WorldEveningStar_FM2:
	smpsFMvoice         $01
	smpsAlterPitch      $F9
	smpsCall            WorldEveningStar_Call2
	smpsAlterPitch      $04
	smpsCall            WorldEveningStar_Call3
	smpsAlterPitch      $FF
	smpsCall            WorldEveningStar_Call2
	smpsCall            WorldEveningStar_Call4
	smpsAlterPitch      $04
	smpsFMvoice         $02

WorldEveningStar_Loop2:
	smpsCall            WorldEveningStar_Call5
	dc.b	nRst, $60
	smpsLoop            $00, $02, WorldEveningStar_Loop2
	smpsJump            WorldEveningStar_Loop2

WorldEveningStar_Call5:
	dc.b	nF4, $0C, nRst, nG4, nRst, nA4, $03, smpsNoAttack
	dc.b	nBb4, $11, nG4, $04, nRst, $0C, nC5, smpsNoAttack
	dc.b	$08, nRst, $04, nC5, $08, nRst, $04, nC5
	dc.b	$08, nRst, $04, nD5, $08, nRst, $04, nBb4
	dc.b	$03, smpsNoAttack, nC5, $05, nBb4, $04, nRst, $08
	dc.b	nG4, $1C, nF4, $0C, nRst, nG4, nRst, nBb4
	dc.b	$14, nG4, $04, nRst, $0C, nF5, smpsNoAttack, $08
	dc.b	nRst, $04, nG5, $08, nRst, $04, nF5, $08
	dc.b	nE5, $04, nRst, $08, nD5, $34, nRst, $0C
	dc.b	nBb4, $14, nRst, $04, nG4, $08, nRst, $04
	dc.b	nBb4, $14, nC5, $04, nRst, $0C, nF5, smpsNoAttack
	dc.b	$0C, nEb5, nD5, $08, nEb5, $04, nRst, $08
	dc.b	nC5, $03, smpsNoAttack, nD5, $09, nRst, $04, nC5
	dc.b	$0C, nBb4, $08, nC5, $0C, nG4, $04, smpsNoAttack
	dc.b	$14, nD5, $4C
	smpsReturn

WorldEveningStar_FM3:
	smpsFMvoice         $01
	smpsCall            WorldEveningStar_Call2
	smpsCall            WorldEveningStar_Call3
	smpsCall            WorldEveningStar_Call2
	smpsCall            WorldEveningStar_Call4
	smpsFMAlterVol      $FB

WorldEveningStar_Loop3:
	smpsCall            WorldEveningStar_Call2
	smpsCall            WorldEveningStar_Call3
	smpsCall            WorldEveningStar_Call2
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	nD4, $0C
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$08, $04
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	$08
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$04
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	$08
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$04
	smpsCall            WorldEveningStar_Call6
	smpsCall            WorldEveningStar_Call2
	smpsCall            WorldEveningStar_Call3
	smpsCall            WorldEveningStar_Call2
	smpsCall            WorldEveningStar_Call4
	smpsLoop            $01, $02, WorldEveningStar_Loop3
	smpsJump            WorldEveningStar_Loop3

WorldEveningStar_Call2:
	dc.b	nD4, $08
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	$04
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$08, $04, $08, $04
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	$0C
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nRst, $0C, nD4, $08, $04
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	$08
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$04
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	$08
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$04
	smpsReturn

WorldEveningStar_Call3:
	dc.b	nRst, $0C, nC4, $08, $04
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	$08
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$04
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	$08
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$04, $08, $04
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	$08
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$04
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	$0C
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$08, $04
	smpsReturn

WorldEveningStar_Call6:
	smpsFMAlterVol      $FE
	dc.b	nRst, $08, nF3, $04, nG3, $08, nBb3, $0C
	dc.b	nG3, $04, nBb3, $08, nC4, $04
	smpsFMAlterVol      $02
	smpsReturn

WorldEveningStar_Call4:
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	nD4, $08
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$04
	smpsLoop            $00, $08, WorldEveningStar_Call4
	smpsReturn

WorldEveningStar_FM4:
	smpsFMvoice         $01
	smpsAlterPitch      $FC
	smpsCall            WorldEveningStar_Call7
	smpsAlterPitch      $FE
	smpsCall            WorldEveningStar_Call8
	smpsAlterPitch      $FD
	smpsCall            WorldEveningStar_Call7
	smpsCall            WorldEveningStar_Call9
	smpsAlterPitch      $09
	smpsFMAlterVol      $FB

WorldEveningStar_Loop4:
	smpsAlterPitch      $FC
	smpsCall            WorldEveningStar_Call7
	smpsAlterPitch      $FE
	smpsCall            WorldEveningStar_Call8
	smpsAlterPitch      $FD
	smpsCall            WorldEveningStar_Call7
	smpsAlterPitch      $09
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	nF3, $0C
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$08, $04
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	$08
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$04
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	$08
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$04
	smpsCall            WorldEveningStar_Call10
	smpsAlterPitch      $FC
	smpsCall            WorldEveningStar_Call7
	smpsAlterPitch      $FE
	smpsCall            WorldEveningStar_Call8
	smpsAlterPitch      $FD
	smpsCall            WorldEveningStar_Call7
	smpsCall            WorldEveningStar_Call9
	smpsAlterPitch      $09
	smpsLoop            $01, $02, WorldEveningStar_Loop4
	smpsJump            WorldEveningStar_Loop4

WorldEveningStar_Call10:
	smpsPan             panRight, $00
	smpsFMAlterVol      $08
	dc.b	nRst, $0B, nF3, $04, nG3, $08, nBb3, $0C
	dc.b	nG3, $04, nBb3, $08, nC4, $01
	smpsPan             panCenter, $00
	smpsFMAlterVol      $F8
	smpsReturn

WorldEveningStar_Call7:
	dc.b	nD4, $08
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	$04
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$08, $04, $08, $04
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	$0C
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nRst, $0C, nD4, $08, $04
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	$08
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$04
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	$08
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$04
	smpsReturn

WorldEveningStar_Call8:
	dc.b	nRst, $0C, nC4, $08, $04
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	$08
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$04
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	$08
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$04, $08, $04
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	$08
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$04
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	$0C
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$08, $04
	smpsReturn

WorldEveningStar_Call9:
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	nD4, $08
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$04
	smpsLoop            $00, $08, WorldEveningStar_Call9
	smpsReturn

WorldEveningStar_FM5:
	smpsFMvoice         $02
	dc.b	nRst, $60, nRst, nRst, nRst
	smpsPan             panRight, $00
	smpsModSet          $05, $01, $03, $02

WorldEveningStar_Jump1:
	dc.b	nRst, $04
	smpsCall            WorldEveningStar_Call5
	dc.b	nRst, $60
	smpsCall            WorldEveningStar_Call5
	dc.b	nRst, $5C
	smpsJump            WorldEveningStar_Jump1

WorldEveningStar_FM6:
	smpsFMvoice         $01
	smpsFMAlterVol      $05
	smpsModSet          $01, $01, $03, $7F
	smpsCall            WorldEveningStar_Call2
	smpsCall            WorldEveningStar_Call3
	smpsCall            WorldEveningStar_Call2
	smpsCall            WorldEveningStar_Call4
	smpsFMAlterVol      $FB
	smpsModSet          $01, $01, $FD, $7F
	smpsFMAlterVol      $FB

WorldEveningStar_Loop6:
	smpsCall            WorldEveningStar_Call11
	smpsCall            WorldEveningStar_Call12
	smpsAlterPitch      $03
	smpsCall            WorldEveningStar_Call11
	smpsAlterPitch      $FD
	dc.b	nRst, $0C, nBb3, $08, $04
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	$08
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$04
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	$08
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$04, nRst, $30
	smpsCall            WorldEveningStar_Call11
	smpsCall            WorldEveningStar_Call12
	smpsAlterPitch      $03
	smpsCall            WorldEveningStar_Call11
	smpsAlterPitch      $FD
	smpsCall            WorldEveningStar_Call13
	smpsLoop            $01, $02, WorldEveningStar_Loop6
	smpsJump            WorldEveningStar_Loop6

WorldEveningStar_Call11:
	dc.b	nG3, $08
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	$04
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$08, $04, $08, $04
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	$0C
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nRst, $0C, nG3, $08, $04
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	$08
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$04
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	$08
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$04
	smpsReturn

WorldEveningStar_Call12:
	dc.b	nRst, $0C, nA3, $08, $04
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	$08
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$04
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	$08
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$04, $08, $04
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	$08
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$04
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	$0C
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$08, $04
	smpsReturn

WorldEveningStar_Call13:
	dc.b	nRst, $08, nBb3, $04

WorldEveningStar_Loop5:
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	$08
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	$04
	smpsLoop            $00, $07, WorldEveningStar_Loop5
	smpsReturn

WorldEveningStar_PSG1:
	smpsPSGvoice        $32
	dc.b	nRst, $60, nRst, nRst, nRst, $30, nG3, $0C
	dc.b	nA3, nBb3, $08, nC4, $04, nD4, $08, nEb4
	dc.b	$04

WorldEveningStar_Jump2:
	dc.b	nF4, $60, smpsNoAttack, $18, nEb4, nD4, nEb4, nD4
	dc.b	$60, smpsNoAttack, $18, nC4, nBb3, nC4, nG3, $60
	dc.b	nFs3, $30, nD3, nG3, $60, nG3, $18, nA3
	dc.b	nBb3, nC4, nF4, $60, smpsNoAttack, $18, nEb4, nD4
	dc.b	nEb4, nD4, $60, smpsNoAttack, $30, nRst, $20, nBb3
	dc.b	$04, nC4, $08, nD4, $04, nG3, $60, nFs3
	dc.b	$30, nD3, nG3, $60, nG3, $18, nA3, nBb3
	dc.b	$0C, nC4, nD4, nEb4
	smpsJump            WorldEveningStar_Jump2

WorldEveningStar_PSG2:
	smpsPSGvoice        $32
	smpsModSet          $04, $01, $01, $03
	dc.b	nRst, $04, nRst, $60, nRst, nRst, nRst, $30
	dc.b	nG3, $0C, nA3, nBb3, $08, nC4, $04, nD4
	dc.b	$08, nEb4, $04

WorldEveningStar_Jump3:
	dc.b	nF4, $60, smpsNoAttack, $18, nEb4, nD4, nEb4, nD4
	dc.b	$60, smpsNoAttack, $18, nC4, nBb3, nC4, nG3, $60
	dc.b	nFs3, $30, nD3, nG3, $60, nG3, $18, nA3
	dc.b	nBb3, nC4, nF4, $60, smpsNoAttack, $18, nEb4, nD4
	dc.b	nEb4, nD4, $60, smpsNoAttack, $30, nRst, $20, nBb3
	dc.b	$04, nC4, $08, nD4, $04, nG3, $60, nFs3
	dc.b	$30, nD3, nG3, $60, nG3, $18, nA3, nBb3
	dc.b	$0C, nC4, nD4, nEb4
	smpsJump            WorldEveningStar_Jump3

WorldEveningStar_Loop18:
	; Unused data
	dc.b	nG2, $08, $04, nD3, $08, nG2, $04
	smpsLoop            $00, $04, WorldEveningStar_Loop18
	smpsReturn

WorldEveningStar_Loop19:
	dc.b	nFs2, $08, $04, nC3, $08, nFs2, $04
	smpsLoop            $00, $04, WorldEveningStar_Loop19
	smpsReturn

WorldEveningStar_PSG3:
	smpsPSGform         $E7

WorldEveningStar_Loop7:
	smpsCall            WorldEveningStar_Call14
	smpsCall            WorldEveningStar_Call15
	smpsLoop            $01, $02, WorldEveningStar_Loop7

WorldEveningStar_Loop8:
	smpsCall            WorldEveningStar_Call14
	smpsCall            WorldEveningStar_Call15
	smpsLoop            $01, $04, WorldEveningStar_Loop8
	smpsCall            WorldEveningStar_Call14
	smpsCall            WorldEveningStar_Call15
	smpsCall            WorldEveningStar_Call14
	smpsPSGvoice        $31
	dc.b	nC4, $08, $04, $08, $04, $08, $04
	smpsPSGvoice        $33
	dc.b	$08
	smpsPSGvoice        $31
	dc.b	$04, nRst, $18, nRst, $08, nC4, $04
	smpsPSGvoice        $33
	dc.b	$08
	smpsPSGvoice        $31
	dc.b	$04
	smpsCall            WorldEveningStar_Call14
	smpsCall            WorldEveningStar_Call15
	smpsCall            WorldEveningStar_Call14
	smpsCall            WorldEveningStar_Call15
	smpsJump            WorldEveningStar_Loop8

WorldEveningStar_Call14:
	smpsPSGvoice        $31
	dc.b	nC4, $08, $04, $08, $04, $04, $04, $04
	dc.b	$08, $04
	smpsLoop            $00, $02, WorldEveningStar_Call14
	smpsReturn

WorldEveningStar_Call15:
	smpsPSGvoice        $31
	dc.b	nC4, $08, $04, $08, $04, $04, $04, $04
	dc.b	$08, $04, $08, $04, $08, $04, $04, $04
	dc.b	$04
	smpsPSGvoice        $33
	dc.b	$0C
	smpsReturn

WorldEveningStar_DAC:
        smpsCall WorldEveningStar_DACPattern0
        smpsCall WorldEveningStar_DACPattern1
        smpsCall WorldEveningStar_DACPattern0
        smpsCall WorldEveningStar_DACPattern2
        smpsCall WorldEveningStar_DACPattern3
WorldEveningStar_DACLoop:
        smpsCall WorldEveningStar_DACPattern4
        smpsCall WorldEveningStar_DACPattern4
        smpsCall WorldEveningStar_DACPattern4
        smpsCall WorldEveningStar_DACPattern4
        smpsCall WorldEveningStar_DACPattern4
        smpsCall WorldEveningStar_DACPattern4
        smpsCall WorldEveningStar_DACPattern4
        smpsCall WorldEveningStar_DACPattern4
        smpsCall WorldEveningStar_DACPattern4
        smpsCall WorldEveningStar_DACPattern4
        smpsCall WorldEveningStar_DACPattern4
        smpsCall WorldEveningStar_DACPattern5
        smpsCall WorldEveningStar_DACPattern4
        smpsCall WorldEveningStar_DACPattern4
        smpsCall WorldEveningStar_DACPattern4
        smpsCall WorldEveningStar_DACPattern4
        smpsJump WorldEveningStar_DACLoop
WorldEveningStar_DACPattern0:
        dc.b dS2Clap,$18
        dc.b dKick,$30
        dc.b dKick,$18
        smpsReturn
WorldEveningStar_DACPattern1:
        dc.b smpsNoAttack,$18
        dc.b dKick,$30
        dc.b dKick,$18
        smpsReturn
WorldEveningStar_DACPattern2:
        dc.b smpsNoAttack,$18
        dc.b dKick,$18
        dc.b dKick,$0C
        dc.b dS2Snare,$08
        dc.b dS2Snare,$04
        dc.b dS2LowTom,$08
        dc.b dS2LowTom,$04
        dc.b dS2LowTom,$08
        dc.b dS2LowTom,$04
        smpsReturn
WorldEveningStar_DACPattern3:
        dc.b dKick,$0C
        dc.b dKick,$0C
        smpsReturn
WorldEveningStar_DACPattern4:
        dc.b dS2Snare,$24
        dc.b dKick,$0C
        dc.b dS2Snare,$08
        dc.b dS2HiTom,$04
        dc.b dS2MidTom,$08
        dc.b dS2LowTom,$04
        dc.b dKick,$0C
        dc.b dKick,$0C
        smpsReturn
WorldEveningStar_DACPattern5:
        dc.b dS2Snare,$14
        dc.b dS2Clap,$24
        dc.b dS2HiTom,$04
        dc.b dS2MidTom,$08
        dc.b dS2LowTom,$04
        dc.b dKick,$0C
        dc.b dKick,$0C
        smpsReturn
WorldEveningStar_Voices:
	; Voice $00
	; $09
	; $52, $51, $01, $01,	$DF, $DF, $9F, $9F
	; $10, $0C, $03, $05,	$12, $0F, $04, $07
	; $7F, $2F, $4F, $9F,	$20, $1C, $19, $80
	smpsVcAlgorithm     $01
	smpsVcFeedback      $01
	smpsVcUnusedBits    $00
	smpsVcDetune        $00, $00, $05, $05
	smpsVcCoarseFreq    $01, $01, $01, $02
	smpsVcRateScale     $02, $02, $03, $03
	smpsVcAttackRate    $1F, $1F, $1F, $1F
	smpsVcAmpMod        $00, $00, $00, $00
	smpsVcDecayRate1    $05, $03, $0C, $10
	smpsVcDecayRate2    $07, $04, $0F, $12
	smpsVcDecayLevel    $09, $04, $02, $07
	smpsVcReleaseRate   $0F, $0F, $0F, $0F
	smpsVcTotalLevel    $80, $19, $1C, $20

	; Voice $01
	; $01
	; $75, $75, $71, $31,	$D5, $55, $96, $94
	; $02, $0B, $05, $0D,	$0A, $0A, $0F, $06
	; $FF, $2F, $3F, $6F,	$25, $2B, $0F, $80
	smpsVcAlgorithm     $01
	smpsVcFeedback      $00
	smpsVcUnusedBits    $00
	smpsVcDetune        $03, $07, $07, $07
	smpsVcCoarseFreq    $01, $01, $05, $05
	smpsVcRateScale     $02, $02, $01, $03
	smpsVcAttackRate    $14, $16, $15, $15
	smpsVcAmpMod        $00, $00, $00, $00
	smpsVcDecayRate1    $0D, $05, $0B, $02
	smpsVcDecayRate2    $06, $0F, $0A, $0A
	smpsVcDecayLevel    $06, $03, $02, $0F
	smpsVcReleaseRate   $0F, $0F, $0F, $0F
	smpsVcTotalLevel    $80, $0F, $2B, $25

	; Voice $02
	; $0D
	; $77, $65, $05, $15,	$1F, $5F, $5F, $5F
	; $00, $10, $08, $10,	$00, $03, $05, $04
	; $0F, $FC, $8C, $CC,	$1F, $80, $80, $80
	smpsVcAlgorithm     $05
	smpsVcFeedback      $01
	smpsVcUnusedBits    $00
	smpsVcDetune        $01, $00, $06, $07
	smpsVcCoarseFreq    $05, $05, $05, $07
	smpsVcRateScale     $01, $01, $01, $00
	smpsVcAttackRate    $1F, $1F, $1F, $1F
	smpsVcAmpMod        $00, $00, $00, $00
	smpsVcDecayRate1    $10, $08, $10, $00
	smpsVcDecayRate2    $04, $05, $03, $00
	smpsVcDecayLevel    $0C, $08, $0F, $00
	smpsVcReleaseRate   $0C, $0C, $0C, $0F
	smpsVcTotalLevel    $80, $80, $80, $1F

	; Voice $03
	; $3C
	; $01, $01, $01, $01,	$1F, $1F, $1F, $1F
	; $00, $00, $00, $00,	$00, $00, $00, $00
	; $FF, $FF, $FF, $FF,	$21, $80, $21, $80
	smpsVcAlgorithm     $04
	smpsVcFeedback      $07
	smpsVcUnusedBits    $00
	smpsVcDetune        $00, $00, $00, $00
	smpsVcCoarseFreq    $01, $01, $01, $01
	smpsVcRateScale     $00, $00, $00, $00
	smpsVcAttackRate    $1F, $1F, $1F, $1F
	smpsVcAmpMod        $00, $00, $00, $00
	smpsVcDecayRate1    $00, $00, $00, $00
	smpsVcDecayRate2    $00, $00, $00, $00
	smpsVcDecayLevel    $0F, $0F, $0F, $0F
	smpsVcReleaseRate   $0F, $0F, $0F, $0F
	smpsVcTotalLevel    $80, $21, $80, $21
