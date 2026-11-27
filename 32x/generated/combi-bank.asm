        cnop 0,4
CombiBankData: incbin "32x/generated/combi-bank.bin"
        even
 if CombiBankData>=$880000
CombiBankPhysical: equ CombiBankData-$880000
 else
CombiBankPhysical: equ CombiBankData
 endc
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
 dc.l $0602DF44,$020CDF44,32
 dc.l $06008DE0,$020A8DE0,706
 dc.l $060098E8,$020A98E8,6597
 dc.l $06008DD8,$020A8DD8,2
 dc.l $0602CC80,$020CCC80,352
 dc.l $0602F878,$020CF878,1
 dc.l 0,0,0
CombiSonicBankList:
 dc.l $0602DF44,$020CDEC4,32
 dc.l $060098E8,$020A311C,5935
 dc.l $0602CC80,$020CC700,352
 dc.l $06009690,CombiBankPhysical+0+$02000000,8
 dc.l $06008DE0,CombiBankPhysical+32+$02000000,556
 dc.l $06008DD8,CombiBankPhysical+2256+$02000000,2
 dc.l $0603C500,CombiBankPhysical+2264+$02000000,128
 dc.l $0600F5A4,CombiBankPhysical+3800+$02000000,153
 dc.l $0602F878,CombiBankPhysical+4412+$02000000,1
 dc.l 0,0,0
CombiKnucklesBankList:
 dc.l $0602DF44,$020CDEC4,32
 dc.l $060098E8,$020A311C,5935
 dc.l $0602CC80,$020CC700,352
 dc.l $060396D8,$020B5994,681
 dc.l $06009690,CombiBankPhysical+0+$02000000,8
 dc.l $06008DE0,CombiBankPhysical+32+$02000000,556
 dc.l $06008DD8,CombiBankPhysical+2256+$02000000,2
 dc.l $0603C500,CombiBankPhysical+2776+$02000000,128
 dc.l $0601752C,CombiBankPhysical+3288+$02000000,128
 dc.l $0600F5A4,CombiBankPhysical+4416+$02000000,153
 dc.l $0602F878,CombiBankPhysical+5028+$02000000,1
 dc.l $0602CC80,CombiBankPhysical+5032+$02000000,352
 dc.l $0602DF44,CombiBankPhysical+6440+$02000000,32
 if CombiBankData>=$880000
 dc.l $060386FC,CombiWaterPointerValue-$880000+$02000000,1
 else
 dc.l $060386FC,CombiWaterPointerValue+$02000000,1
 endc
 dc.l 0,0,0
CombiNormalKnucklesBankList:
 dc.l $0602DF44,$020CDF44,32
 dc.l $06008DE0,$020A8DE0,706
 dc.l $060098E8,$020A98E8,6597
 dc.l $06008DD8,$020A8DD8,2
 dc.l $0602CC80,$020CCC80,352
 dc.l $0602F878,$020CF878,1
 dc.l $060396D8,$020B5994,681
 dc.l 0,0,0
CombiWaterPointerValue: dc.l CombiBankPhysical+6568+$02000000
