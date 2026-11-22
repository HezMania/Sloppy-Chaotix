        cnop 0,4
CombiBankData: incbin "32x/generated/combi-bank.bin"
        even
Combi_CloneNoTail: equ CombiBankData+0
Combi_CloneFrames: equ CombiBankData+32
Combi_CloneOffsets: equ CombiBankData+2256
Combi_CloneSonicPairs: equ CombiBankData+2264
Combi_CloneKnucklesPairs: equ CombiBankData+2776
Combi_CloneKnucklesPalette: equ CombiBankData+3288
Combi_CloneSonicPortrait: equ CombiBankData+3800
Combi_CloneSonicPortraitPointer: equ CombiBankData+4412
Combi_CloneKnucklesPortrait: equ CombiBankData+4416
Combi_CloneKnucklesPortraitPointer: equ CombiBankData+5028
Combi_CloneKnucklesLife: equ CombiBankData+5032
Combi_CloneKnucklesName: equ CombiBankData+6440
Combi_CloneWater: equ CombiBankData+6568
Combi_CloneWaterPointer: equ CombiBankData+10664
Combi_CloneFrameIDs: equ CombiBankData+10668
Combi_CloneGaitPhase: equ CombiBankData+10924
CombiWaterPointerFix: equ CombiBankData+10664
CombiNormalBankList:
 dc.l $0602DEF8,$020CDEF8,32
 dc.l $06008D94,$020A8D94,706
 dc.l $0600989C,$020A989C,6597
 dc.l $06008D8C,$020A8D8C,2
 dc.l $0602CC34,$020CCC34,352
 dc.l $0602F82C,$020CF82C,1
 dc.l 0,0,0
CombiSonicBankList:
 dc.l $0602DEF8,$020CDE78,32
 dc.l $0600989C,$020A30D0,5935
 dc.l $0602CC34,$020CC6B4,352
 dc.l $06009644,CombiBankData+0+$02000000,8
 dc.l $06008D94,CombiBankData+32+$02000000,556
 dc.l $06008D8C,CombiBankData+2256+$02000000,2
 dc.l $0603C3E4,CombiBankData+2264+$02000000,128
 dc.l $0600F558,CombiBankData+3800+$02000000,153
 dc.l $0602F82C,CombiBankData+4412+$02000000,1
 dc.l 0,0,0
CombiKnucklesBankList:
 dc.l $0602DEF8,$020CDE78,32
 dc.l $0600989C,$020A30D0,5935
 dc.l $0602CC34,$020CC6B4,352
 dc.l $06039638,$020B5948,681
 dc.l $06009644,CombiBankData+0+$02000000,8
 dc.l $06008D94,CombiBankData+32+$02000000,556
 dc.l $06008D8C,CombiBankData+2256+$02000000,2
 dc.l $0603C3E4,CombiBankData+2776+$02000000,128
 dc.l $060174E0,CombiBankData+3288+$02000000,128
 dc.l $0600F558,CombiBankData+4416+$02000000,153
 dc.l $0602F82C,CombiBankData+5028+$02000000,1
 dc.l $0602CC34,CombiBankData+5032+$02000000,352
 dc.l $0602DEF8,CombiBankData+6440+$02000000,32
 dc.l $0603865C,CombiWaterPointerValue+$02000000,1
 dc.l 0,0,0
CombiNormalKnucklesBankList:
 dc.l $0602DEF8,$020CDEF8,32
 dc.l $06008D94,$020A8D94,706
 dc.l $0600989C,$020A989C,6597
 dc.l $06008D8C,$020A8D8C,2
 dc.l $0602CC34,$020CCC34,352
 dc.l $0602F82C,$020CF82C,1
 dc.l $06039638,$020B5948,681
 dc.l 0,0,0
CombiWaterPointerValue: dc.l Combi_CloneWater+$02000000
