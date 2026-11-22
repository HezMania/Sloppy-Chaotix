; Generated local original World score; S1/S2 DAC drums.
WorldHyperHyper_Header:
	smpsHeaderStartSong 3
	smpsHeaderVoice     WorldHyperHyper_Voices
	smpsHeaderChan      $06, $03
	smpsHeaderTempo     $01, $26
	smpsHeaderDAC       WorldHyperHyper_DAC
	smpsHeaderFM        WorldHyperHyper_FM1, $00, $0C
	smpsHeaderFM        WorldHyperHyper_FM2, $00, $12
	smpsHeaderFM        WorldHyperHyper_FM3, $00, $12
	smpsHeaderFM        WorldHyperHyper_FM4, $00, $12
	smpsHeaderFM        WorldHyperHyper_FM5, $00, $0E
	smpsHeaderPSG       WorldHyperHyper_PSG1, $00, $00, $00, $36
	smpsHeaderPSG       WorldHyperHyper_PSG2, $00, $02, $00, $36
	smpsHeaderPSG       WorldHyperHyper_PSG3, $23, $02, $00, $31

WorldHyperHyper_FM1:
	smpsFMvoice         $00
	dc.b	nRst, $60, nRst, nRst, nRst, $06, nG2, nRst
	dc.b	nG2, nRst, $18, nRst, $06, nG2, nF2, nD2
	dc.b	nRst, nG1, nRst, nG1
	smpsCall            WorldHyperHyper_Call1

WorldHyperHyper_Loop1:
	smpsCall            WorldHyperHyper_Call2
	dc.b	nRst, $30
	smpsCall            WorldHyperHyper_Call2
	dc.b	nRst, $0C, nEb1, nRst, $06, nF1, $12
	smpsCall            WorldHyperHyper_Call1
	smpsAlterPitch      $FE
	smpsCall            WorldHyperHyper_Call2
	dc.b	nRst, $30
	smpsCall            WorldHyperHyper_Call2
	smpsAlterPitch      $02
	dc.b	nRst, $0C, nAb1, nRst, $06, nBb1, $12
	smpsCall            WorldHyperHyper_Call1
	smpsLoop            $00, $02, WorldHyperHyper_Loop1
	smpsJump            WorldHyperHyper_Loop1

WorldHyperHyper_Call2:
	dc.b	nG1, $0C, nRst, $06, nF1, $0C, nRst, $06
	dc.b	nG1, $0C
	smpsReturn

WorldHyperHyper_Call1:
	smpsCall            WorldHyperHyper_Call2
	dc.b	nRst, $30
	smpsCall            WorldHyperHyper_Call2
	dc.b	nRst, $06, nE3, nC3, nG2, nF2, nE2, nC2
	dc.b	nG1
	smpsReturn

WorldHyperHyper_FM2:
	smpsFMvoice         $01
	dc.b	nRst, $60, nRst, nRst, nRst, nRst, nRst, $30
	smpsCall            WorldHyperHyper_Call3

WorldHyperHyper_Jump1:
	smpsCall            WorldHyperHyper_Call4
	dc.b	nD4, $12, nC4, nD4, $0C
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	nD4
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nBb3
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	nBb3, $06
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nC4, $12
	smpsCall            WorldHyperHyper_Call5
	smpsAlterPitch      $FE
	smpsCall            WorldHyperHyper_Call4
	smpsAlterPitch      $02
	dc.b	nC4, $12, nBb3, nC4, $0C
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	$0C
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nEb4
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	nEb4, $06
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nF4, $12
	smpsCall            WorldHyperHyper_Call5
	smpsCall            WorldHyperHyper_Call4
	dc.b	nD4, $12, nC4, nD4, $0C
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	nD4
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nBb3
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	nBb3, $06
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nC4, $12
	smpsCall            WorldHyperHyper_Call5
	smpsAlterPitch      $FE
	smpsCall            WorldHyperHyper_Call4
	smpsAlterPitch      $02
	dc.b	nC4, $12, nBb3, nC4, $06, nRst, $12, nEb4
	dc.b	$0C
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	nEb4, $06
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nF4, $12
	smpsCall            WorldHyperHyper_Call5
	smpsJump            WorldHyperHyper_Jump1

WorldHyperHyper_Call3:
	smpsFMvoice         $03
	dc.b	nF6, $06, nE6, nC6, nG5, nF5, nE5, nC5
	dc.b	nG4
	smpsFMvoice         $01
	smpsReturn

WorldHyperHyper_Call4:
	dc.b	nD4, $12, nC4, nD4, $0C, nF4, $12, nE4
	dc.b	nC4, $0C
	smpsReturn

WorldHyperHyper_Call5:
	smpsCall            WorldHyperHyper_Call4
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	nC4, $06
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nC4, $12, nD4, $18
	smpsCall            WorldHyperHyper_Call3
	smpsReturn

WorldHyperHyper_FM3:
	smpsFMvoice         $01
	dc.b	nRst, $60, nRst, nRst, nRst, nRst, nRst, $30
	smpsCall            WorldHyperHyper_Call6

WorldHyperHyper_Jump2:
	smpsCall            WorldHyperHyper_Call7
	dc.b	nA3, $12, nG3, nA3, $0C
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	nA3
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nG3
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	nG3, $06
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nA3, $12
	smpsCall            WorldHyperHyper_Call7
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	nG3, $06
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nG3, $12, nA3, $18
	smpsCall            WorldHyperHyper_Call6
	smpsAlterPitch      $FE
	smpsCall            WorldHyperHyper_Call7
	smpsAlterPitch      $02
	dc.b	nG3, $12, nF3, nG3, $0C
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	nG3, $0C
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nC4
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	nC4, $06
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nD4, $12
	smpsCall            WorldHyperHyper_Call7
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	nG3, $06
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nG3, $12, nA3, $18
	smpsCall            WorldHyperHyper_Call6
	smpsCall            WorldHyperHyper_Call7
	dc.b	nA3, $12, nG3, nA3, $0C
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	nA3
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nG3
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	nG3, $06
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nA3, $12
	smpsCall            WorldHyperHyper_Call7
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	nG3, $06
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nG3, $12, nA3, $18
	smpsCall            WorldHyperHyper_Call6
	smpsAlterPitch      $FE
	smpsCall            WorldHyperHyper_Call7
	smpsAlterPitch      $02
	dc.b	nG3, $12, nF3, nG3, $06, nRst, $12, nC4
	dc.b	$0C
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	nC4, $06
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nD4, $12
	smpsCall            WorldHyperHyper_Call7
	smpsFMAlterVol      $0A
	smpsPan             panRight, $00
	dc.b	nG3, $06
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nG3, $12, nA3, $18
	smpsCall            WorldHyperHyper_Call6
	smpsJump            WorldHyperHyper_Jump2

WorldHyperHyper_Call6:
	smpsFMvoice         $03
	smpsFMAlterVol      $05
	smpsPan             panLeft, $00
	dc.b	nRst, $05, nF6, $06, nE6, nC6, nG5
	smpsPan             panRight, $00
	dc.b	nF5, nE5, nC5, nG4, $01
	smpsFMvoice         $01
	smpsFMAlterVol      $FB
	smpsPan             panCenter, $00
	smpsReturn

WorldHyperHyper_Call7:
	dc.b	nG3, $12, nG3, nA3, $0C, nC4, $12, nC4
	dc.b	nG3, $0C
	smpsReturn

WorldHyperHyper_FM4:
	smpsFMvoice         $02
	dc.b	nRst, $04
	smpsFMAlterVol      $01

WorldHyperHyper_Loop2:
	smpsPan             panLeft, $00
	smpsCall            WorldHyperHyper_Call8
	smpsPan             panRight, $00
	smpsCall            WorldHyperHyper_Call8
	smpsLoop            $01, $0B, WorldHyperHyper_Loop2
	smpsPan             panLeft, $00
	smpsCall            WorldHyperHyper_Call8
	smpsPan             panRight, $00
	dc.b	nC3, $06, nF3, nD3, nG3, $02
	smpsPan             panCenter, $00
	smpsFMAlterVol      $FF
	smpsFMvoice         $01

WorldHyperHyper_Jump3:
	smpsCall            WorldHyperHyper_Call9
	dc.b	nG3, $12, nF3, nG3, $0C
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	nG3, $0C
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nEb3
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	nEb3, $06
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nF3, $12
	smpsCall            WorldHyperHyper_Call9
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	nF3, $06
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nF3, $12, nG3, $48
	smpsAlterPitch      $FE
	smpsCall            WorldHyperHyper_Call9
	smpsAlterPitch      $02
	dc.b	nF3, $12, nEb3, nF3, $0C
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	nF3, $0C
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nAb3
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	nAb3, $06
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nBb3, $12
	smpsCall            WorldHyperHyper_Call9
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	nF3, $06
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nF3, $12, nG3, $48
	smpsCall            WorldHyperHyper_Call9
	dc.b	nG3, $12, nF3, nG3, $0C
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	nG3, $0C
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nEb3
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	nEb3, $06
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nF3, $12
	smpsCall            WorldHyperHyper_Call9
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	nF3, $06
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nF3, $12, nG3, $48
	smpsAlterPitch      $FE
	smpsCall            WorldHyperHyper_Call9
	smpsAlterPitch      $02
	dc.b	nF3, $12, nEb3, nF3, $06, nRst, $12, nAb3
	dc.b	$0C
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	nAb3, $06
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nBb3, $12
	smpsCall            WorldHyperHyper_Call9
	smpsFMAlterVol      $0A
	smpsPan             panLeft, $00
	dc.b	nF3, $06
	smpsFMAlterVol      $F6
	smpsPan             panCenter, $00
	dc.b	nF3, $12, nG3, $48
	smpsJump            WorldHyperHyper_Jump3

WorldHyperHyper_Call9:
	dc.b	nF3, $12, nF3, nF3, $0C, nG3, $12, nG3
	dc.b	nF3, $0C
	smpsReturn

WorldHyperHyper_Call8:
	dc.b	nC3, $06, nF3, nD3, nG3
	smpsReturn

WorldHyperHyper_FM5:
	smpsFMvoice         $02

WorldHyperHyper_Loop3:
	smpsCall            WorldHyperHyper_Call10
	smpsLoop            $01, $06, WorldHyperHyper_Loop3

WorldHyperHyper_Loop4:
	smpsCall            WorldHyperHyper_Call10
	smpsLoop            $01, $04, WorldHyperHyper_Loop4
	smpsAlterPitch      $FE
	smpsCall            WorldHyperHyper_Call10
	smpsCall            WorldHyperHyper_Call10
	smpsAlterPitch      $02
	smpsCall            WorldHyperHyper_Call10
	smpsCall            WorldHyperHyper_Call10

WorldHyperHyper_Loop5:
	smpsCall            WorldHyperHyper_Call10
	smpsLoop            $01, $04, WorldHyperHyper_Loop5
	smpsAlterPitch      $FE
	smpsCall            WorldHyperHyper_Call10
	smpsAlterPitch      $02
	dc.b	nBb2, $06, nEb3, nC3, nF3, nBb2, nEb3, nC3
	dc.b	nRst, nRst, nRst, nC3, nF3, nBb2, nEb3, nC3
	dc.b	nF3
	smpsCall            WorldHyperHyper_Call10
	smpsCall            WorldHyperHyper_Call10
	smpsJump            WorldHyperHyper_Loop4

WorldHyperHyper_Call10:
	dc.b	nC3, $06, nF3, nD3, nG3
	smpsLoop            $00, $04, WorldHyperHyper_Call10
	smpsReturn

WorldHyperHyper_FM6:
	smpsFMvoice         $04
	dc.b	nRst, $60, nRst, nRst, nRst, nRst, nRst
	smpsJump            WorldHyperHyper_Jump4

	; Unused data
	smpsStop

WorldHyperHyper_PSG1:
	smpsPSGvoice        $35
	dc.b	nRst, $60, nRst, nRst, nRst, nRst
	smpsModSet          $01, $06, $01, $01
	smpsPSGAlterVol     $02
	dc.b	nE5, $60
	smpsModSet          $00, $00, $00, $00
	smpsPSGAlterVol     $FE

WorldHyperHyper_Jump4:
	smpsCall            WorldHyperHyper_Call11
	dc.b	nRst, $0C, nC4, $18, nA3, $06, nRst, nC4
	dc.b	$12, nD4, $06, nRst, $0C, nEb4, smpsNoAttack, $0C
	dc.b	nD4, $06, nRst, nEb4, nD4, nRst, nC4, $12
	dc.b	nAb3, nBb3, nC4, $0C, nRst, nG3, nRst, nBb3
	dc.b	$03, smpsNoAttack, nB3, $0F, nG3, $06, nRst, $0C
	dc.b	nF3, smpsNoAttack, $06, nRst, nG3, $54
	smpsCall            WorldHyperHyper_Call11
	dc.b	nRst, $0C, nC4, $18, nA3, $06, nRst, nC4
	dc.b	$12, nD4, $06, nRst, $0C, nEb4, smpsNoAttack, $0C
	dc.b	nD4, $06, nRst, nEb4, nD4, nRst, nC4, $06
	dc.b	nRst, $0C, nAb3, $12, nBb3, nC4, $0C, nRst
	dc.b	nG3, nRst, nBb3, $03, smpsNoAttack, nB3, $0F, nG3
	dc.b	$06, nRst, $0C, nF3, smpsNoAttack, $06, nRst, nG3
	dc.b	$54
	smpsJump            WorldHyperHyper_Jump4

WorldHyperHyper_Call12:
	dc.b	nF3, $0C, nRst, nG3, nRst, nBb3, $03, smpsNoAttack
	dc.b	nB3, $0F, nG3, $06, nRst, $0C
	smpsReturn

WorldHyperHyper_Call11:
	smpsCall            WorldHyperHyper_Call12
	dc.b	nC4, $0C, smpsNoAttack, $0C, nB3, $06, nRst, nC4
	dc.b	nD4, nRst, nG3, $30, nRst, $06
	smpsCall            WorldHyperHyper_Call12
	dc.b	nF4, $0C, smpsNoAttack, $06, nRst, nG4, nRst, nF4
	dc.b	nE4, nRst, nD4, $30, nRst, $06
	smpsReturn

WorldHyperHyper_PSG2:
	smpsPSGvoice        $35
	dc.b	nRst, $60, nRst, nRst, nRst, nRst
	smpsModSet          $01, $06, $01, $01
	smpsPSGAlterVol     $02
	dc.b	nRst, $04, nE5, $5C
	smpsModSet          $00, $00, $00, $00
	smpsPSGAlterVol     $FE
	smpsModSet          $01, $01, $01, $03

WorldHyperHyper_Jump5:
	dc.b	nRst, $06
	smpsCall            WorldHyperHyper_Call11
	dc.b	nRst, $0C, nC4, $18, nA3, $06, nRst, nC4
	dc.b	$12, nD4, $06, nRst, $0C, nEb4, smpsNoAttack, $0C
	dc.b	nD4, $06, nRst, nEb4, nD4, nRst, nC4, $12
	dc.b	nAb3, nBb3, nC4, $0C, nRst, nG3, nRst, nBb3
	dc.b	$03, smpsNoAttack, nB3, $0F, nG3, $06, nRst, $0C
	dc.b	nF3, smpsNoAttack, $06, nRst, nG3, $54
	smpsCall            WorldHyperHyper_Call11
	dc.b	nRst, $0C, nC4, $18, nA3, $06, nRst, nC4
	dc.b	$12, nD4, $06, nRst, $0C, nEb4, smpsNoAttack, $0C
	dc.b	nD4, $06, nRst, nEb4, nD4, nRst, nRst, $06
	dc.b	nRst, $0C, nAb3, $12, nBb3, nC4, $0C, nRst
	dc.b	nG3, nRst, nBb3, $03, smpsNoAttack, nB3, $0F, nG3
	dc.b	$06, nRst, $0C, nF3, smpsNoAttack, $06, nRst, nG3
	dc.b	$4E
	smpsJump            WorldHyperHyper_Jump5

WorldHyperHyper_PSG3:
	smpsPSGform         $E7

WorldHyperHyper_Loop6:
	smpsCall            WorldHyperHyper_Call13
	smpsLoop            $01, $05, WorldHyperHyper_Loop6
	smpsCall            WorldHyperHyper_Call14

WorldHyperHyper_Loop7:
	smpsCall            WorldHyperHyper_Call13
	smpsLoop            $01, $03, WorldHyperHyper_Loop7
	smpsCall            WorldHyperHyper_Call14
	smpsLoop            $02, $02, WorldHyperHyper_Loop7

WorldHyperHyper_Loop8:
	smpsCall            WorldHyperHyper_Call13
	smpsLoop            $01, $03, WorldHyperHyper_Loop8
	smpsCall            WorldHyperHyper_Call14
	smpsCall            WorldHyperHyper_Call13
	smpsPSGvoice        $31
	dc.b	nC4, $06, $06
	smpsPSGvoice        $33
	dc.b	$0C
	smpsPSGvoice        $31
	dc.b	$06, $06, $06, nRst, nRst, $0C
	smpsPSGvoice        $33
	dc.b	$0C
	smpsPSGvoice        $31
	dc.b	$06, $06
	smpsPSGvoice        $33
	dc.b	$0C
	smpsCall            WorldHyperHyper_Call13
	smpsCall            WorldHyperHyper_Call14
	smpsJump            WorldHyperHyper_Loop7

WorldHyperHyper_Call13:
	smpsPSGvoice        $31
	dc.b	nC4, $06, $06
	smpsPSGvoice        $33
	dc.b	$0C
	smpsLoop            $00, $04, WorldHyperHyper_Call13
	smpsReturn

WorldHyperHyper_Call14:
	smpsPSGvoice        $31
	dc.b	nC4, $04, $04, $04, $06, $06, $06, $06
	dc.b	$06, $06, $06, $06
	smpsPSGvoice        $33
	dc.b	$0C, $0C, $0C
	smpsReturn

WorldHyperHyper_DAC:
        smpsCall WorldHyperHyper_DACPattern0
        smpsCall WorldHyperHyper_DACPattern1
        smpsCall WorldHyperHyper_DACPattern0
        smpsCall WorldHyperHyper_DACPattern1
        smpsCall WorldHyperHyper_DACPattern0
        smpsCall WorldHyperHyper_DACPattern2
        smpsCall WorldHyperHyper_DACPattern0
WorldHyperHyper_DACLoop:
        smpsCall WorldHyperHyper_DACPattern1
        smpsCall WorldHyperHyper_DACPattern0
        smpsCall WorldHyperHyper_DACPattern1
        smpsCall WorldHyperHyper_DACPattern0
        smpsCall WorldHyperHyper_DACPattern1
        smpsCall WorldHyperHyper_DACPattern0
        smpsCall WorldHyperHyper_DACPattern2
        smpsCall WorldHyperHyper_DACPattern0
        smpsCall WorldHyperHyper_DACPattern1
        smpsCall WorldHyperHyper_DACPattern0
        smpsCall WorldHyperHyper_DACPattern1
        smpsCall WorldHyperHyper_DACPattern0
        smpsCall WorldHyperHyper_DACPattern1
        smpsCall WorldHyperHyper_DACPattern0
        smpsCall WorldHyperHyper_DACPattern2
        smpsCall WorldHyperHyper_DACPattern0
        smpsJump WorldHyperHyper_DACLoop
WorldHyperHyper_DACPattern0:
        dc.b dS2Kick,$12
        dc.b dS2Kick,$06
        dc.b dS2Snare,$0C
        dc.b dS2Kick,$18
        dc.b dS2Kick,$0C
        dc.b dS2Snare,$06
        dc.b dS2Kick,$12
        smpsReturn
WorldHyperHyper_DACPattern1:
        dc.b dS2Kick,$12
        dc.b dS2Kick,$06
        dc.b dS2Snare,$0C
        dc.b dS2Kick,$18
        dc.b dS2Kick,$06
        dc.b dS2Kick,$06
        dc.b dS2Snare,$06
        dc.b dS2Kick,$0C
        dc.b dS2Snare,$06
        smpsReturn
WorldHyperHyper_DACPattern2:
        dc.b dS2Kick,$0C
        dc.b dS2Snare,$06
        dc.b dS2Kick,$06
        dc.b dS2Snare,$0C
        dc.b dS2Snare,$04
        dc.b dS2Snare,$04
        dc.b dS2Snare,$04
        dc.b dS2Snare,$06
        dc.b dS2Snare,$06
        dc.b dS2Snare,$06
        dc.b dS2Snare,$06
        dc.b dS2LowTom,$06
        dc.b dS2LowTom,$06
        dc.b dS2LowTom,$06
        dc.b dS2LowTom,$06
        smpsReturn
WorldHyperHyper_Voices:
	; Voice $00
	; $3B
	; $58, $31, $04, $02,	$DF, $9F, $9F, $9F
	; $14, $08, $0E, $07,	$10, $0E, $0F, $07
	; $6F, $7F, $3F, $8F,	$05, $14, $18, $80
	smpsVcAlgorithm     $03
	smpsVcFeedback      $07
	smpsVcUnusedBits    $00
	smpsVcDetune        $00, $00, $03, $05
	smpsVcCoarseFreq    $02, $04, $01, $08
	smpsVcRateScale     $02, $02, $02, $03
	smpsVcAttackRate    $1F, $1F, $1F, $1F
	smpsVcAmpMod        $00, $00, $00, $00
	smpsVcDecayRate1    $07, $0E, $08, $14
	smpsVcDecayRate2    $07, $0F, $0E, $10
	smpsVcDecayLevel    $08, $03, $07, $06
	smpsVcReleaseRate   $0F, $0F, $0F, $0F
	smpsVcTotalLevel    $80, $18, $14, $05

	; Voice $01
	; $2C
	; $34, $75, $34, $36,	$1F, $5D, $9F, $5C
	; $03, $0C, $03, $0C,	$02, $06, $02, $06
	; $AF, $8F, $AF, $8F,	$1A, $80, $27, $80
	smpsVcAlgorithm     $04
	smpsVcFeedback      $05
	smpsVcUnusedBits    $00
	smpsVcDetune        $03, $03, $07, $03
	smpsVcCoarseFreq    $06, $04, $05, $04
	smpsVcRateScale     $01, $02, $01, $00
	smpsVcAttackRate    $1C, $1F, $1D, $1F
	smpsVcAmpMod        $00, $00, $00, $00
	smpsVcDecayRate1    $0C, $03, $0C, $03
	smpsVcDecayRate2    $06, $02, $06, $02
	smpsVcDecayLevel    $08, $0A, $08, $0A
	smpsVcReleaseRate   $0F, $0F, $0F, $0F
	smpsVcTotalLevel    $80, $27, $80, $1A

	; Voice $02
	; $3A
	; $07, $06, $02, $01,	$5F, $5F, $5F, $9F
	; $09, $02, $0A, $AC,	$02, $16, $54, $09
	; $5F, $7F, $AF, $6F,	$18, $17, $1B, $80
	smpsVcAlgorithm     $02
	smpsVcFeedback      $07
	smpsVcUnusedBits    $00, $01, $00, $00, $00
	smpsVcDetune        $00, $00, $00, $00
	smpsVcCoarseFreq    $01, $02, $06, $07
	smpsVcRateScale     $02, $01, $01, $01
	smpsVcAttackRate    $1F, $1F, $1F, $1F
	smpsVcAmpMod        $01, $00, $00, $00
	smpsVcDecayRate1    $0C, $0A, $02, $09
	smpsVcDecayRate2    $09, $54, $16, $02
	smpsVcDecayLevel    $06, $0A, $07, $05
	smpsVcReleaseRate   $0F, $0F, $0F, $0F
	smpsVcTotalLevel    $80, $1B, $17, $18

	; Voice $03
	; $2D
	; $77, $65, $05, $15,	$1F, $5F, $5F, $5F
	; $00, $03, $03, $05,	$00, $01, $02, $01
	; $0F, $1C, $1C, $1C,	$22, $83, $80, $80
	smpsVcAlgorithm     $05
	smpsVcFeedback      $05
	smpsVcUnusedBits    $00
	smpsVcDetune        $01, $00, $06, $07
	smpsVcCoarseFreq    $05, $05, $05, $07
	smpsVcRateScale     $01, $01, $01, $00
	smpsVcAttackRate    $1F, $1F, $1F, $1F
	smpsVcAmpMod        $00, $00, $00, $00
	smpsVcDecayRate1    $05, $03, $03, $00
	smpsVcDecayRate2    $01, $02, $01, $00
	smpsVcDecayLevel    $01, $01, $01, $00
	smpsVcReleaseRate   $0C, $0C, $0C, $0F
	smpsVcTotalLevel    $80, $80, $83, $22

	; Voice $04
	; $1C
	; $33, $02, $04, $34,	$5F, $FF, $5F, $FF
	; $05, $05, $05, $07,	$15, $10, $21, $13
	; $9F, $3F, $5F, $AF,	$30, $80, $02, $84
	smpsVcAlgorithm     $04
	smpsVcFeedback      $03
	smpsVcUnusedBits    $00
	smpsVcDetune        $03, $00, $00, $03
	smpsVcCoarseFreq    $04, $04, $02, $03
	smpsVcRateScale     $03, $01, $03, $01
	smpsVcAttackRate    $3F, $1F, $3F, $1F
	smpsVcAmpMod        $00, $00, $00, $00
	smpsVcDecayRate1    $07, $05, $05, $05
	smpsVcDecayRate2    $13, $21, $10, $15
	smpsVcDecayLevel    $0A, $05, $03, $09
	smpsVcReleaseRate   $0F, $0F, $0F, $0F
	smpsVcTotalLevel    $84, $02, $80, $30
