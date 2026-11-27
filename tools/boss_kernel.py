"""Specialize the resident Egg polygon/sampler ABI for other bosses."""
import re,struct,subprocess,json,os
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'
PREPARED_NAMES=('cttz','ssz','aa','bbz','final')
PALETTE=r"""EggPalette:
        mov.l r6,@-r15
        mov.l r7,@-r15
        mov.l r8,@-r15
        mov.l r9,@-r15
        mov r1,r7
        mov.l @(56,r7),r0
        add r7,r0
        mov.l @r0,r2
        cmp/pz r2
        bt BossPaletteDelta
        mov #0,r2
        mov.l r2,@r0
        mov.l @(8,r7),r1
        add r7,r1
        mov.l #$20004200,r2
        mov #96,r3
        mov.l #$2000410A,r4
        mov.w #$2000,r5
BossPaletteInitial:
        mov.w @r4,r0
        tst r5,r0
        bt BossPaletteInitial
        mov.w @r1+,r0
        mov.w r0,@r2
        add #2,r2
        dt r3
        bf BossPaletteInitial
BossPaletteDelta:
        mov.l @(48,r7),r8
        add r7,r8
        mov.l #EggObjectCountAddress,r0
        mov.l @r0,r9
        mov.l #EggObjectFrameAddress,r6
        mov.l #$2000410A,r4
        mov.w #$2000,r5
        tst r9,r9
        bt BossPaletteDone
BossPaletteRecord:
        mov.w @(4,r6),r0
        mov.w #$C021,r1
        cmp/eq r1,r0
        bf BossPaletteNext
        mov.w @r6,r0
        extu.b r0,r0
        mov.b @(r0,r8),r0
        extu.b r0,r0
        tst r0,r0
        bt BossPaletteNext
        mov #95,r1
        cmp/hi r1,r0
        bt BossPaletteNext
        shll r0
        mov.l #$20004200,r2
        add r0,r2
BossPaletteWait:
        mov.w @r4,r0
        tst r5,r0
        bt BossPaletteWait
        mov.w @(2,r6),r0
        mov.w r0,@r2
BossPaletteNext:
        add #6,r6
        dt r9
        bf BossPaletteRecord
BossPaletteDone:
        mov.l @r15+,r9
        mov.l @r15+,r8
        mov.l @r15+,r7
        mov.l @r15+,r6
        rts
        nop
        lits
"""
def specialize(name,report):
 text=(ROOT/'32x/egg-kernel.asm').read_text()
 # Egg's rendezvous belongs to its master pass; these banks use their own.
 text=text.replace('EggOrderedCockpit: equ 1-EggSerializeVDP','EggOrderedCockpit: equ 0')
 text=text.replace('EggSplitY: equ 80','EggSplitY: equ 112')
 text=text.replace('        mov.l r4,@(48,r14)\n', '''        mov.l r4,@(48,r14)
        mov.l @(56,r2),r0
        add r2,r0
        add #4,r0
        mov.l #$20000000,r3
        or r3,r0
        mov.l r0,@(12,r14)
''',1)
 a=text.index('EggPalette:');b=text.index('EggSpecial:',a);text=text[:a]+PALETTE+text[b:]
 a=text.index('EggNotRing:');b=text.index('EggFlatVertices:',a)
 text=text[:a]+r"""EggNotRing:
        cmp/eq #33,r0
        bf BossNotPalette
        bra KReturn
        nop
BossNotPalette:
        cmp/eq #38,r0
        bf BossNotCompactRect
        mov.l #BossCompactRect,r0
        add r7,r0
        jmp @r0
        nop
BossNotCompactRect:
        cmp/eq #42,r0
        bf BossNotWireMesh
        mov.l #BossWireMesh,r0
        add r7,r0
        jmp @r0
        nop
BossNotWireMesh:
        mov #39,r3
        cmp/hs r3,r0
        bf BossNotWirePolygon
        mov #41,r3
        cmp/hi r3,r0
        bt BossNotWirePolygon
        mov.l #BossWirePolygon,r3
        add r7,r3
        jmp @r3
        nop
BossNotWirePolygon:
        cmp/eq #34,r0
        bf BossNotViewport
        bra BossViewport
        nop
BossNotViewport:
        tst #128,r0
        bt BossFlatColor
        bra EggScaled
        nop
BossFlatColor:
        mov.l @(56,r2),r0
        add r2,r0
        add #4,r0
        mov.l #$20000000,r3
        or r3,r0
        mov.l r0,@(12,r14)
        mov.l @(48,r2),r0
        add r2,r0
        mov r0,r2
        mov r5,r0
        and #127,r0
        mov.b @(r0,r2),r0
        extu.b r0,r0
        mov.l r0,@(4,r14)
        mov r5,r0
        shlr8 r0
        and #3,r0
        cmp/eq #3,r0
        bf BossFlatVertices
        bra EggMeshTransform
        nop
BossFlatVertices:
"""+text[b:]
 if name=='kai':
  text=text.replace('BossNotViewport:\n', '''BossNotViewport:
        cmp/eq #35,r0
        bf BossNotKaiField
        mov.l #BossKaiField,r0
        add r7,r0
        jmp @r0
        nop
BossNotKaiField:
''')
  text+='\n        include "32x/kai-field-kernel.asm"\n'
 else:
  text=text.replace('BossNotViewport:\n', '''BossNotViewport:
        cmp/eq #36,r0
        bf BossNotParticleTick
        mov.l #BossDissolveTick,r0
        add r7,r0
        jmp @r0
        nop
BossNotParticleTick:
        cmp/eq #37,r0
        bf BossNotDissolve
        mov.l #BossDissolveSpawn,r0
        add r7,r0
        jmp @r0
        nop
BossNotDissolve:
''')
  text=text.replace('        mov.l r2,@r0\n        mov.l @(8,r7),r1','''        mov.l r2,@r0
        sts.l pr,@-r15
        mov.l @(32,r7),r0
        add r7,r0
        mov.l #BossDissolveInit-EggBankInit,r1
        add r1,r0
        jsr @r0
        nop
        lds.l @r15+,pr
        mov.l @(8,r7),r1''',1)
  text+='''
        if EggMasterMode=0
        include "32x/boss-dissolve-pipeline.asm"
        else
BossDissolveSpawn:
BossDissolveTick:
        mov.l #KReturn,r0
        add r7,r0
        jmp @r0
        nop
        lits
BossDissolveInit:
        rts
        nop
        cnop 0,4
BossDissolveDataOffset: dc.l 0
        endc
'''
 a=text.index('EggRing:')
 text=text[:a]+r"""BossViewport:
        mov.l @(56,r14),r7
        mov.l #BossClipState,r8
        add r7,r8
        mov r1,r9
        add #-6,r9
        mov.w @r9,r0
        mov.l r0,@r8
        mov.w @(2,r9),r0
        mov.l r0,@(8,r8)
        mov.w @r1,r0
        mov.l r0,@(4,r8)
        mov.w @(2,r1),r0
        mov.l r0,@(12,r8)
        bra KReturn
        nop
        cnop 0,4
BossClipState: dc.l 0,319,0,223
"""+text[a:]
 a=text.index('EggRing:');b=text.index('EggClear:',a)
 text=text[:a]+f"""EggRing:
        mov.l #EggRingPhaseAddress,r0
        mov.l @r0,r0
        and #7,r0
        add #{report['ring_first_model']},r0
        or #128,r0
        mov r0,r5
        mov.l @(56,r14),r7
        mov.l #BossRingScale,r1
        add r7,r1
        add #6,r1
        bra EggScaled
        nop
        cnop 0,4
BossRingScale: dc.w 256,256,$C001
        cnop 0,4
"""+text[b:]
 a=text.index('EggCompact:');b=text.index('EggMeshTransform:',a);text=text[:a]+text[b:]
 text=text.replace('EggScaled:', '''EggScaled:
        mov #-1,r0
        mov.l r0,@(4,r14)
''')
 text=text.replace('''        add #-6,r1
        mov.w @r1,r0
        mov.l r0,@(8,r14)
        mov.w @(2,r1),r0
        mov.l r0,@(36,r14)''','''        mov.w #256,r0
        mov.l r0,@(8,r14)
        mov.l r0,@(36,r14)
        mov.l #EggObjectFrameAddress,r2
        cmp/eq r2,r1
        bt BossScaleReady
        mov r1,r2
        add #-2,r2
        mov.w @r2,r0
        mov.w #$C001,r3
        cmp/eq r3,r0
        bf BossScaleReady
        add #-4,r2
        mov.w @r2,r0
        mov.l r0,@(8,r14)
        mov.w @(2,r2),r0
        mov.l r0,@(36,r14)
BossScaleReady:''')
 a=text.index('        mov.w @(2,r1),r0',text.index('EggMeshTransform:'));b=text.index('        mov.l r13,@(40,r14)',a)
 text=text[:a]+f"""        mov.b @(3,r1),r0
        extu.b r0,r0
        shll2 r0
        mov.l #BossMeshCatalog,r12
        add r7,r12
        mov.l @(r0,r12),r0
        add r0,r12
        mov.w @r12+,r13
"""+text[b:]
 text=text.replace('EggMeshOutput: dcb.w 12,0','EggMeshOutput: dcb.w 48,0').replace('KVertices: dcb.l 16,0','KVertices: dcb.l 32,0')
 a=text.index('EggTriangle:');b=text.index('        cnop 0,4',a)
 text=text[:a]+f'BossMeshCatalog: incbin "32x/generated/boss-{name}-meshes.bin"\n'+text[b:]
 text=text.replace('and #31,r0','and #127,r0')
 if name in ('bbz','aa','final'):
  text=text.replace('EggSourceLimits: incbin "32x/generated/egg-row-limits.bin"',f'''EggSourceLimits:
        if EggMasterMode=0
        incbin "32x/generated/boss-{name}-row-limits.bin"
        else
        dc.l 0
        endc''')
 else:
  a=text.index('        mov.l #EggSourceLimits,r3');b=text.index('        mov.l @r2,r1',a);text=text[:a]+text[b:]
  a=text.index('        mov r1,r0\n        shll2 r0\n        mov.l @(4,r14),r3',text.index('EggScaledNewRow:'))
  b=text.index('EggScaleContinue0_1:',a)
  text=text[:a]+"        mov #0,r2\n        mov r12,r0\n"+text[b:]
  text=text.replace('EggSourceLimits: incbin "32x/generated/egg-row-limits.bin"','')
 text=text.replace('        incbin "32x/generated/egg-rings.bin"','')
 # Reject invalid external model IDs before indexing resident descriptors.
 # Source compound lists can contain absent frames; the native adapter also
 # rejects them, while this guard prevents a malformed packet reading code.
 point='        mov.l @r2,r1\n        add r2,r1\n        mov.l @(r0,r1),r1'
 text=text.replace(point,'''        mov.l @(16,r2),r1
        shll2 r1
        cmp/hs r1,r0
        bf BossScaledModelValid
        bra KReturn
        nop
BossScaledModelValid:
'''+point,1)
 # Apply source viewport bounds before the existing framebuffer clipping.
 a=text.index('KFillClip:');b=text.index('KFillSpan:',a)
 region=text[a:b].replace('KFillLeftReady:',r"""KFillLeftReady:
        mov.l @(56,r14),r0
        mov.l #BossClipState,r1
        add r0,r1
        mov.l @r1,r0
        cmp/ge r0,r2
        bt BossClipLeftReady
        mov r0,r2
BossClipLeftReady:
        mov.l @(4,r1),r0
        cmp/ge r3,r0
        bt BossClipRightReady
        mov r0,r3
BossClipRightReady:
        mov.l @(8,r1),r0
        cmp/ge r0,r7
        bf KFillNext
        mov.l @(12,r1),r0
        cmp/ge r7,r0
        bf KFillNext
""")
 text=text[:a]+region+text[b:]
 for label,target,offset,mode in [('EggScaledTop',7,8,'min'),('EggScaledBottom',8,12,'max'),('EggScaledLeft',9,0,'min'),('EggScaledRight',10,4,'max')]:
  load='mov.l @r1,r0'if offset==0 else f'mov.l @({offset},r1),r0'
  compare=f'cmp/ge r0,r{target}'if mode=='min'else f'cmp/ge r{target},r0'
  text=text.replace(label+':',f'''{label}:
        mov.l @(56,r14),r0
        mov.l #BossClipState,r1
        add r0,r1
        {load}
        {compare}
        bt BossClip{label}
        mov r0,r{target}
BossClip{label}:
''')
 a=text.index('EggScaledBlitAlign:');b=text.index('EggScaledNextRow:',a)
 text=text[:a]+r"""EggScaledBlitAlign:
        mov r1,r0
        tst #3,r0
        bt BossScaledLong
        mov.b @r11+,r0
        tst r0,r0
        bt BossScaledAlignSkip
        mov.b r0,@r1
BossScaledAlignSkip:
        add #1,r1
        dt r2
        bt EggScaledNextRow
        bra EggScaledBlitAlign
        nop
BossScaledLong:
        mov #4,r3
        cmp/hs r3,r2
        bf BossScaledTail
        mov r11,r0
        and #3,r0
        tst r0,r0
        bt BossScaledAlignedLoad
        mov r11,r3
        shlr2 r3
        shll2 r3
        mov.l @(4,r3),r5
        cmp/eq #2,r0
        bt BossScaledLoadHalf
        cmp/eq #1,r0
        bt BossScaledLoadOne
        mov.l @r3,r0
        shll16 r0
        shll8 r0
        shlr8 r5
        bra BossScaledMergeLoad
        nop
BossScaledLoadOne:
        mov.l @r3,r0
        shll8 r0
        shlr16 r5
        shlr8 r5
        bra BossScaledMergeLoad
        nop
BossScaledLoadHalf:
        mov.l @r3,r0
        xtrct r0,r5
        mov r5,r0
        bra BossScaledLoaded
        nop
BossScaledMergeLoad:
        or r5,r0
        bra BossScaledLoaded
        nop
BossScaledAlignedLoad:
        mov.l @r11,r0
BossScaledLoaded:
        mov.l r0,@r1
BossScaledSkipLong:
        add #4,r11
        add #4,r1
        add #-4,r2
        bra BossScaledLong
        nop
BossScaledTail:
        tst r2,r2
        bt EggScaledNextRow
BossScaledTailByte:
        mov.b @r11+,r0
        tst r0,r0
        bt BossScaledTailSkip
        mov.b r0,@r1
BossScaledTailSkip:
        add #1,r1
        dt r2
        bf BossScaledTailByte
"""+text[b:]
 if name=='cttz':
  assert report['frame_ids'].get('55:23')==23,'Inline Work compounds require the original frame23/model23 mapping'
  # Destination alignment is fixed for the remaining row. Dispatch the two
  # common source phases once, then copy sixteen pixels per loop iteration.
  text=text.replace('        bt BossScaledLong\n','        bt BossScaledRowDispatch\n',1)
  text=text.replace('BossScaledLong:\n','''BossScaledRowDispatch:
        mov #16,r3
        cmp/hs r3,r2
        bf BossScaledLong
        mov r11,r0
        and #3,r0
        tst r0,r0
        bt BossScaledSixteenAligned
        cmp/eq #2,r0
        bf BossScaledLong
        mov r11,r3
        add #-2,r3
BossScaledSixteenHalf:
        mov.l @r3+,r0
        mov.l @r3,r5
        xtrct r0,r5
        mov.l r5,@r1
        mov.l @r3+,r0
        mov.l @r3,r5
        xtrct r0,r5
        mov.l r5,@(4,r1)
        mov.l @r3+,r0
        mov.l @r3,r5
        xtrct r0,r5
        mov.l r5,@(8,r1)
        mov.l @r3+,r0
        mov.l @r3,r5
        xtrct r0,r5
        mov.l r5,@(12,r1)
        add #16,r1
        add #-16,r2
        mov #16,r0
        cmp/hs r0,r2
        bt BossScaledSixteenHalf
        mov r3,r11
        add #2,r11
        bra BossScaledLong
        nop
BossScaledSixteenAligned:
        mov.l @r11+,r0
        mov.l r0,@r1
        mov.l @r11+,r0
        mov.l r0,@(4,r1)
        mov.l @r11+,r0
        mov.l r0,@(8,r1)
        mov.l @r11+,r0
        mov.l r0,@(12,r1)
        add #16,r1
        add #-16,r2
        cmp/hs r3,r2
        bt BossScaledSixteenAligned
BossScaledLong:
''',1)
 # All boss palette mutations target a frame-owned shadow when the
 # experimental pipeline is enabled; ordinary rendering keeps physical CRAM.
 text=text.replace('mov.l #$20004200,r2','mov.l #BossPaletteTargetAddress,r2\n        mov.l @r2,r2')
 for wait,ready in [('BossPaletteInitial','BossPaletteInitialReady'),('BossPaletteWait','BossPaletteDeltaReady')]:
  marker=wait+':\n'
  # Physical CRAM still waits for VDP permission. The uncached SDRAM shadow
  # has no such hardware restriction and cannot recolor the visible frame.
  text=text.replace(marker,marker+f'''        mov r2,r0
        shlr16 r0
        shlr8 r0
        cmp/eq #$20,r0
        bf {ready}
''')
  at=text.index(wait+':');end=text.index('        mov.w ',text.index('        bt '+wait,at)+len('        bt '+wait))
  text=text[:end]+ready+':\n'+text[end:]
 if report.get('slice_source'):
  from boss_slices import specialize_slices
  text=specialize_slices(text,report)
 if name not in ('cttz','final'):
  # Only these two source encounters submit mesh catalog records. Reclaim
  # the unused projector, sine table and scratch in the other resident banks.
  a=text.index('EggMeshTransform:');b=text.index('EggScaled:',a)
  text=text[:a]+'''EggMeshTransform:
        bra KReturn
        nop
        lits
'''+text[b:]
 text=text.replace('EggScaledRow:', '''        bra BossScaledRowsBegin
        nop
        lits
BossScaledRowsBegin:
EggScaledRow:''')
 text=text.replace('EggDivide:\n', '''EggDivide:
        mov.w #256,r3
        cmp/eq r3,r2
        bf BossDivideHardware
        cmp/pz r0
        bf BossDivideUnityNegative
        shlr8 r0
        rts
        nop
BossDivideUnityNegative:
        neg r0,r0
        shlr8 r0
        neg r0,r0
        rts
        nop
BossDivideHardware:
''')
 # Unity, unmirrored rows can read resident decoded pixels directly. Avoid
 # filling an identical intermediate row buffer, while retaining masked
 # writes and the byte path whenever source/destination alignment differs.
 anchor='        mov.l r1,@(48,r14)\n        mov.l @(56,r14),r1'
 text=text.replace(anchor,'''        mov.l r1,@(48,r14)
        mov.w #256,r0
        cmp/eq r0,r4
        bf BossScaledSampleRow
        mov.l @(36,r14),r3
        cmp/eq r0,r3
        bf BossScaledSampleRow
        tst r5,r5
        bf BossScaledMirrorReady
        mov r13,r0
        shlr8 r0
        add r0,r11
        mov r11,r0
        xor r1,r0
        tst #3,r0
        bt BossScaledDirectAligned
        bra EggScaledBlitAlign
        nop
BossScaledDirectAligned:
        bra EggScaledBlitAlign
        nop
BossScaledMirrorReady:
        mov r13,r0
        shlr8 r0
        mov r11,r3
        sub r0,r3
        mov r3,r0
        add r1,r0
        tst #3,r0
        bt BossScaledMirrorDirect
        bra BossScaledSampleRow
        nop
BossScaledMirrorDirect:
        mov r3,r11
BossScaledMirrorAlign:
        mov r1,r0
        tst #3,r0
        bt BossScaledMirrorLong
        add #-1,r11
        mov.b @r11,r0
        tst r0,r0
        bt BossScaledMirrorAlignSkip
        mov.b r0,@r1
BossScaledMirrorAlignSkip:
        add #1,r1
        dt r2
        bf BossScaledMirrorAlign
        bra EggScaledNextRow
        nop
BossScaledMirrorLong:
        mov #4,r3
        cmp/hs r3,r2
        bf BossScaledMirrorTail
        mov r11,r5
        add #-4,r5
        mov.l @r5,r0
        tst r0,r0
        bt BossScaledMirrorSkipLong
        swap.b r0,r0
        swap.w r0,r0
        swap.b r0,r0
        mov.l r0,@r1
BossScaledMirrorSkipLong:
        add #-4,r11
        add #4,r1
        add #-4,r2
        bra BossScaledMirrorLong
        nop
BossScaledMirrorTail:
        tst r2,r2
        bt BossScaledMirrorDone
BossScaledMirrorTailByte:
        add #-1,r11
        mov.b @r11,r0
        tst r0,r0
        bt BossScaledMirrorTailSkip
        mov.b r0,@r1
BossScaledMirrorTailSkip:
        add #1,r1
        dt r2
        bf BossScaledMirrorTailByte
BossScaledMirrorDone:
        bra EggScaledNextRow
        nop
BossScaledSampleRow:
        mov.l @(56,r14),r1''')
 decode='''        mov.l #EggDecodePoseAddress,r0
        jsr @r0
        nop
        mov.l r9,@(32,r14)
'''
 text=text.replace(decode,'',1)
 point='''        mov.l r0,@(28,r14)
        bra EggUnionStart
'''
 visible='''        mov.l r0,@(28,r14)
        mov.l @(24,r14),r0
        cmp/pz r0
        bf BossScaledInvisible
        mov.l @(28,r14),r0
        cmp/pz r0
        bf BossScaledInvisible
        mov.l @(16,r14),r0
        mov.w #319,r1
        cmp/gt r1,r0
        bt BossScaledInvisible
        mov.l @(20,r14),r0
        mov.w #223,r1
        cmp/gt r1,r0
        bf BossScaledDecodeVisible
BossScaledInvisible:
        bra KReturn
        nop
BossScaledDecodeVisible:
        mov.l @(44,r14),r3
        mov.l @(40,r14),r4
'''+decode+'''        bra EggUnionStart
'''
 # Restrict the replacement to scaled setup, keeping polygon setup untouched.
 a=text.index('EggScaled:');b=text.index('EggDivide:',a)
 text=text[:a]+text[a:b].replace(point,visible,1)+text[b:]
 # The master dispatch explicitly rejects scaled sprites and rings. Preserve
 # its polygon reciprocal table, but reclaim unreachable sampling/decoder
 # code and the row buffer for the resident decoded-pose tail.
 a=text.index('EggScaled:');b=text.index('EggBankOffset:',a)
 master_draw=text[a:b];master_draw=master_draw[master_draw.index('EggDivide:'):]
 if 'BossSlicePhase:' in master_draw:master_draw=master_draw[:master_draw.index('BossSlicePhase:')]
 text=text[:a]+'''        if EggMasterMode=0
'''+text[a:b]+'''        else
EggScaled:
        bra KReturn
        nop
        lits
'''+master_draw+'''
        endc
'''+text[b:]
 a=text.index('EggLZDecode:');b=text.index('EggMeshTransform:',a)
 text=text[:a]+'''        if EggMasterMode=0
'''+text[a:b]+'''        else
EggLZDecode:
        rts
        nop
        lits
        endc
'''+text[b:]
 text=text.replace('EggScaleRowBuffer: dcb.b 324,0','''EggScaleRowBuffer:
        dcb.b 324,0
''')
 text=text.replace('KState: dcb.l 16,0','KState: dcb.l 24,0').replace('KState: dcb.l 17,0','KState: dcb.l 24,0')
 a=text.index('EggUnionStart:');b=text.index('EggRectReady:',a)
 region=text[a:b]
 for old,new in [('mov.l @(16,r14),r0','mov.l @r4,r0'),('mov.l @(20,r14),r0','mov.l @(4,r4),r0'),('mov.l @(24,r14),r0','mov.l @(8,r4),r0'),('mov.l @(28,r14),r0','mov.l @(12,r4),r0')]:region=region.replace(old,new)
 clipped='''        mov r14,r4
        add #80,r4
        mov.l @(16,r14),r0
        cmp/pz r0
        bt BossDirtyLeft
        mov #0,r0
BossDirtyLeft:
        mov.l r0,@r4
        mov.l @(24,r14),r0
        mov.w #319,r2
        cmp/gt r2,r0
        bf BossDirtyRight
        mov r2,r0
BossDirtyRight:
        mov.l r0,@(8,r4)
        mov.l @r4,r2
        cmp/gt r0,r2
        bf BossDirtyXVisible
        bra KReturn
        nop
BossDirtyXVisible:
        mov.l @(20,r14),r0
        cmp/pz r0
        bt BossDirtyTop
        mov #0,r0
BossDirtyTop:
        mov.l r0,@(4,r4)
        mov.l @(28,r14),r0
        mov.w #223,r2
        cmp/gt r2,r0
        bf BossDirtyBottom
        mov r2,r0
BossDirtyBottom:
        mov.l r0,@(12,r4)
        mov.l @(4,r4),r2
        cmp/gt r0,r2
        bf BossDirtyVisible
        bra KReturn
        nop
BossDirtyVisible:
'''
 region=region.replace('        endc\n','        endc\n'+clipped,1)
 text=text[:a]+region+text[b:]
 text=text.replace('''        bt EggPolygonDraw
        bra EggDrawScaled''','''        bt EggPolygonDraw
        if EggMasterMode=0
        mov.l @(56,r14),r0
        mov.l #BossPublishScaled,r1
        add r0,r1
        jsr @r1
        nop
        endc
        bra EggDrawScaled''',1)
 text=text.replace('KReturn:\n','''KReturn:
        if EggMasterMode=0
        mov.l @(56,r14),r0
        mov.l #BossWaitScaled,r1
        add r0,r1
        jsr @r1
        nop
        endc
''',1)
 text=text.replace('BossClipEggScaledTop:\n','''BossClipEggScaledTop:
        if EggMasterMode=0
        mov.l #BossObjectWorkerStatusAddress,r0
        mov.l @r0,r0
        cmp/eq #2,r0
        bf BossSlaveScaledFull
        mov #EggSplitY,r0
        cmp/ge r0,r7
        bt BossSlaveScaledFull
        mov r0,r7
BossSlaveScaledFull:
        endc
''')
 text=text.replace('BossClipEggScaledBottom:\n','''BossClipEggScaledBottom:
        if EggMasterMode=1
        mov #EggSplitY-1,r0
        cmp/ge r8,r0
        bt BossMasterScaledBottom
        mov r0,r8
BossMasterScaledBottom:
        endc
''')
 if name in ('bbz','ssz','aa','final'):
  text=text.replace('EggDrawScaled:\n','''EggDrawScaled:
        mov.l @(60,r14),r0
        and #3,r0
        mov.l r0,@(60,r14)
''')
  text=text.replace('EggScaledRow:\n','''        mov.w #256,r0
        cmp/eq r0,r4
        bf EggScaledRow
        mov.l @(36,r14),r1
        cmp/eq r0,r1
        bf EggScaledRow
        mov.l @(60,r14),r0
        tst #1,r0
        bf EggScaledRow
        mov r7,r1
        mov.l @(20,r14),r0
        sub r0,r1
        mov r12,r3
        mov.l @(60,r14),r0
        tst #2,r0
        bt BossUnityFirstRow
        mov.l @(40,r14),r0
        add #-1,r0
        sub r1,r0
        mov r0,r1
        neg r3,r3
BossUnityFirstRow:
        mov.l r3,@(28,r14)
        mulu.w r12,r1
        sts macl,r0
        mov.l @(32,r14),r1
        add r0,r1
        mov.l @(16,r14),r0
        add r9,r1
        sub r0,r1
        mov.l r1,@(24,r14)
        mov.l @(60,r14),r0
        or #4,r0
        mov.l r0,@(60,r14)
BossUnityWholeRow:
        mov.l @(24,r14),r11
        mov.l @(28,r14),r0
        add r11,r0
        mov.l r0,@(24,r14)
        mov r7,r0
        shll8 r0
        shll r0
        add r9,r0
        mov.l @r14,r1
        add r0,r1
        mov r10,r2
        bra EggScaledBlitAlign
        nop
        lits
EggScaledRow:
''')
  text=text.replace('EggScaledNextRow:\n','''EggScaledNextRow:
        mov.l @(60,r14),r0
        tst #4,r0
        bt BossOrdinaryNextRow
        add #1,r7
        cmp/ge r7,r8
        bf BossUnityRowsDone
        bra BossUnityWholeRow
        nop
BossUnityRowsDone:
        bra KReturn
        nop
BossOrdinaryNextRow:
''')
 if name=='kai':
  text=text.replace('        mov.l r0,@(40,r14)\n        mov.l @(16,r14),r0','''        mov.l r0,@(40,r14)
        mov.w @(14,r1),r0
        tst r0,r0
        bt BossKaiEightBit
        mov r9,r0
        mov.l #$80000000,r3
        or r3,r0
        mov.l r0,@(4,r14)
BossKaiEightBit:
        mov.l @(16,r14),r0''',1)
  # The descriptor width remains the original width for all transforms.
  text=text.replace('BossScaledDecodeVisible:\n','''BossScaledDecodeVisible:
''',1)
  text=text.replace('''        mov.l @(40,r14),r4
        mov.l #EggDecodePoseAddress,r0''','''        mov.l @(40,r14),r4
        mov.l @(4,r14),r0
        cmp/eq #-1,r0
        bt BossKaiDecodeFull
        shlr r3
        add #16,r9
BossKaiDecodeFull:
        mov.l #EggDecodePoseAddress,r0''',1)
  text=text.replace('''        sts macl,r11
        mov.l @(32,r14),r0''','''        sts macl,r11
        mov.l @(4,r14),r0
        cmp/eq #-1,r0
        bt BossKaiFullStride
        shlr r11
BossKaiFullStride:
        mov.l @(32,r14),r0''')
  text=text.replace('''        add r0,r11
        mov.l @(60,r14),r0
        mov #0,r5''','''        add r0,r11
        mov.l @(4,r14),r0
        cmp/eq #-1,r0
        bt BossKaiRowReady
        mov.l #$7FFFFFFF,r1
        and r0,r1
        mov.l @(56,r14),r3
        mov.l #EggBankOffset,r0
        add r3,r0
        mov.l @r0,r0
        sub r0,r3
        mov.l @(44,r3),r0
        add r0,r3
        mov r3,r1
        mov #78,r0
        shll2 r0
        shll r0
        add r0,r3
        if EggMasterMode
        add #96,r3
        add #96,r3
        endc
        mov r12,r13
        shlr r13
BossKaiExpandPair:
        mov.b @r11+,r0
        extu.b r0,r0
        shll r0
        mov.w @(r0,r1),r0
        mov.w r0,@r3
        add #2,r3
        dt r13
        bf BossKaiExpandPair
        sub r12,r3
        mov r3,r11
BossKaiRowReady:
        mov.l @(60,r14),r0
        mov #0,r5''')
 if name=='aa':
  text=text.replace('        mov.l r0,@(40,r14)\n        mov.l @(16,r14),r0',"""        mov.l r0,@(40,r14)
        mov.w @(14,r1),r0
        cmp/eq #4,r0
        bf BossRawDescriptorReady
        mov #-2,r0
        mov.l r0,@(4,r14)
BossRawDescriptorReady:
        mov.l @(16,r14),r0""",1)
  text=text.replace('BossScaledDecodeVisible:\n',"""BossScaledDecodeVisible:
        mov.l @(4,r14),r0
        cmp/eq #-2,r0
        bf BossRawDecodeNormal
        mov.l r9,@(32,r14)
        mov #-1,r0
        mov.l r0,@(4,r14)
        bra EggUnionStart
        nop
        lits
BossRawDecodeNormal:
""",1)
 if name=='ssz':
  text=text.replace('        mov.l r0,@(40,r14)\n        mov.l @(16,r14),r0','''        mov.l r0,@(40,r14)
        mov.w @(14,r1),r0
        cmp/eq #2,r0
        bf BossMonoDescriptorReady
        mov r9,r0
        mov.l #$80000000,r3
        or r3,r0
        mov.l r0,@(4,r14)
BossMonoDescriptorReady:
        mov.l @(16,r14),r0''',1)
  text=text.replace('''        mov.l @(40,r14),r4
        mov.l #EggDecodePoseAddress,r0''','''        mov.l @(40,r14),r4
        mov.l @(4,r14),r0
        cmp/eq #-1,r0
        bt BossMonoDecodeNormal
        mov.w #256,r0
        mov.l @(8,r14),r1
        cmp/eq r0,r1
        bf BossMonoDecodeScaled
        mov.l @(36,r14),r1
        cmp/eq r0,r1
        bf BossMonoDecodeScaled
        mov.l r9,@(32,r14)
        bra EggUnionStart
        nop
BossMonoDecodeScaled:
        mov.w @r9,r0
        extu.w r0,r0
        add r0,r9
        mov #-1,r0
        mov.l r0,@(4,r14)
BossMonoDecodeNormal:
        mov.l #EggDecodePoseAddress,r0''',1)
  text=text.replace('''        sub r9,r10
        add #1,r10
        mov.l @(44,r14),r12''','''        sub r9,r10
        add #1,r10
        mov.l @(4,r14),r0
        cmp/eq #-1,r0
        bt BossMonoOrdinaryRaster
        mov.l @(56,r14),r0
        mov.l #BossMonoDraw,r1
        add r0,r1
        jmp @r1
        nop
BossMonoOrdinaryRaster:
        mov.l @(44,r14),r12''')
  text+='\n        include "32x/boss-mono-kernel.asm"\n'
 if name=='kai':
  text=text.replace('''        sub r9,r10
        add #1,r10
        mov.l @(44,r14),r12''','''        sub r9,r10
        add #1,r10
        mov.l @(4,r14),r0
        cmp/eq #-1,r0
        bt BossKaiOrdinaryRaster
        mov.w #256,r0
        mov.l @(8,r14),r1
        cmp/eq r0,r1
        bf BossKaiOrdinaryRaster
        mov.l @(36,r14),r1
        cmp/eq r0,r1
        bf BossKaiOrdinaryRaster
        mov.l @(60,r14),r0
        tst #1,r0
        bf BossKaiOrdinaryRaster
        mov.l @(56,r14),r0
        mov.l #BossKaiPackedUnity,r1
        add r0,r1
        jmp @r1
        nop
BossKaiOrdinaryRaster:
        mov.l @(44,r14),r12''')
  text+='\n        include "32x/kai-packed-kernel.asm"\n        include "32x/kai-unity-kernel.asm"\n        include "32x/kai-dirty-kernel.asm"\n'
 text+='\n        include "32x/boss-parallel-kernel.asm"\n'
 text+='\n        include "32x/boss-rect-kernel.asm"\n'
 if name=='ssz':
  text=text.replace('BossNotPalette:\n', '''BossNotPalette:
        mov #64,r3
        cmp/hs r3,r0
        bf BossNotSSZPanel
        mov #97,r3
        cmp/hi r3,r0
        bt BossNotSSZPanel
        mov.l #BossSSZPanel,r0
        add r7,r0
        jmp @r0
        nop
BossNotSSZPanel:
''')
  # The twelve six-byte records are copied verbatim from the imported
  # original source table; offsets and dimensions remain signed words/bytes.
  source=(ROOT/'_inc/Chaotix Boss Source.asm').read_text()
  table=source.split('CB_unk_9D303E:',1)[1]
  values=re.findall(r'dc\.b\s+(\$[0-9A-Fa-f]+|\d+)',table)[:72]
  assert len(values)==72
  text+='\n        include "32x/boss-ssz-panel-kernel.asm"\n'
  text+='\n        align 2\nBossSSZPanelTable:\n        dc.b '+','.join(values)+'\n'
 text+='\n        include "32x/boss-polygon-kernel.asm"\n'
 # Alternate synchronization addresses so a successful poll read cannot
 # leave a dynamic recompiler's idle flag armed after the loop exits.
 for label,base,temp in [('EggCockpitWaitMaster','r0','r2'),('EggDiagnosticWaitMaster','r0','r2'),('BossPaletteInitial','r4','r0'),('BossPaletteWait','r4','r0')]:
  text=text.replace(label+':\n',label+f':\n        mov.l #BossObjectWorkerStatusAddress,{temp}\n        mov.l @{temp},{temp}\n')
 text=text.replace('''        mov.l r2,@(12,r1)
        rts
        nop''','''        mov.l r2,@(12,r1)
        ; A clipped start can skip several positive-height segments.
        ; Advance until this edge actually reaches the current scanline.
        cmp/gt r10,r7
        bt EggWalkEdge
        rts
        nop''',1)
 if name in PREPARED_NAMES:
  text=text.replace('KState: dcb.l 24,0','KState: dcb.l 28,0')
  publish='''        if EggMasterMode=0
        mov.l @(56,r14),r0
        mov.l #BossPublishScaled,r1
        add r0,r1
        jsr @r1
        nop
        endc
'''
  a=text.index('EggRectReady:');b=text.index('EggPolygonDraw:',a)
  section=text[a:b].replace(publish,'')
  section=section.replace('EggRectReady:\n','EggRectReady:\n'+publish)
  text=text[:a]+section+text[b:]
  text=text.replace('''        mov.l @(44,r14),r0
        mov.l #EggEdges-KVertices,r12
        add r0,r12''','''        mov.l @(56,r14),r0
        mov.l #EggEdges,r12
        add r0,r12''')
  if name!='cttz':
   # Vertices belong to the source CPU, but the master's reciprocal table
   # remains relative to its own immutable kernel, not that vertex pointer.
   text=text.replace('''        mov.l @(44,r14),r0
        mov.l #EggReciprocal-KVertices,r3
        add r0,r3''','''        mov.l @(56,r14),r0
        mov.l #EggReciprocal,r3
        add r0,r3''')
  text=text.replace('        mov #EggSplitY-1,r0','        mov r14,r0\n        add #64,r0\n        mov.l @(4,r0),r0\n        add #-1,r0')
  text=text.replace('        mov #EggSplitY,r0','        mov r14,r0\n        add #64,r0\n        mov.l @(4,r0),r0')
 if name=='cttz':
  text=text.replace('BossScaledDecodeVisible:\n','''BossScaledDecodeVisible:
        mov.l @(4,r14),r0
        cmp/eq #-2,r0
        bf BossRawBodyDecodeNormal
        mov.l r9,@(32,r14)
        mov #-1,r0
        mov.l r0,@(4,r14)
        bra EggUnionStart
        nop
        lits
BossRawBodyDecodeNormal:
''',1)
  from build_boss_row_kernel import build
  build(report['row_codec_modes'])
  text=text.replace('        mov.l r0,@(40,r14)\n        mov.l @(16,r14),r0','''        mov.l r0,@(40,r14)
        mov.w @(14,r1),r0
        cmp/eq #4,r0
        bt BossRawDescriptor
        cmp/eq #5,r0
        bf BossIndexedCheckMode
        mov.l #$80000000,r3
        or r3,r9
BossRawDescriptor:
        mov #-2,r0
        mov.l r0,@(4,r14)
        bra BossIndexedDescriptorReady
        nop
BossIndexedCheckMode:
        cmp/eq #3,r0
        bf BossIndexedDescriptorReady
        mov r9,r0
        mov.l #$80000000,r3
        or r3,r0
        mov.l r0,@(4,r14)
BossIndexedDescriptorReady:
        mov.l @(16,r14),r0''',1)
  text=text.replace('''        mov.l @(40,r14),r4
        mov.l #EggDecodePoseAddress,r0''','''        mov.l @(40,r14),r4
        mov.l @(4,r14),r0
        cmp/eq #-1,r0
        bt BossIndexedDecodeNormal
        mov.l r9,@(32,r14)
        bra EggUnionStart
        nop
BossIndexedDecodeNormal:
        mov.l #EggDecodePoseAddress,r0''',1)
  text=text.replace('''        mulu.w r1,r12
        sts macl,r11
        mov.l @(32,r14),r0
        add r0,r11
        mov.l @(60,r14),r0''','''        mov.l @(4,r14),r0
        cmp/eq #-1,r0
        bt BossIndexedRegularRow
        mov r1,r2
        mov.l @(32,r14),r1
        mov r12,r3
        mov.l @(60,r14),r0
        tst #1,r0
        bf BossIndexedFullWidth
        ; Only the source prefix that can reach the visible right edge is
        ; needed. Hidden suffix bytes stay private and are never sampled.
        mov r9,r3
        add r10,r3
        add #-1,r3
        mov.l @(16,r14),r0
        sub r0,r3
        mulu.w r4,r3
        sts macl,r3
        shlr8 r3
        add #1,r3
        cmp/ge r3,r12
        bt BossIndexedFullWidth
        mov r12,r3
BossIndexedFullWidth:
        mov.l @(56,r14),r0
        mov.l #BossDecodeIndexedRow,r5
        add r0,r5
        jsr @r5
        nop
        bra BossIndexedRowReady
        nop
BossIndexedRegularRow:
        mulu.w r1,r12
        sts macl,r11
        mov.l @(32,r14),r0
        add r0,r11
BossIndexedRowReady:
        mov.l @(60,r14),r0''')
  start=text.index('EggReciprocal:');end=text.index('EggScaleRowBuffer:',start)
  values=[int(n)for line in text[start:end].splitlines()if'dc.l'in line for n in line.split('dc.l')[1].split(',')]
  (OUT/'boss-shared-reciprocal.bin').write_bytes(struct.pack('>'+str(len(values))+'I',*values))
  text=text[:start]+'BossSharedReciprocalOffset: dc.l 0\n        cnop 0,4\n'+text[end:]
  text=text.replace('''        mov.l @(44,r14),r0
        mov.l #EggReciprocal-KVertices,r3
        add r0,r3''','''        mov.l @(56,r14),r0
        mov.l #BossSharedReciprocalOffset,r3
        add r0,r3
        mov.l @r3,r3''')
  text+='\n        include "32x/generated/boss-row-decoder.asm"\n'
  text=text.replace('mov.l #BossMeshCatalog,r12\n        add r7,r12','mov.l #BossSharedMeshOffset,r12\n        add r7,r12\n        mov.l @r12,r12')
  text=text.replace('mov.l #EggOriginalSine,r9\n        add r7,r9','mov.l #BossSharedSineOffset,r9\n        add r7,r9\n        mov.l @r9,r9')
  text=text.replace('BossMeshCatalog: incbin "32x/generated/boss-cttz-meshes.bin"','BossSharedMeshOffset: dc.l 0')
  text=text.replace('EggOriginalSine: incbin "32x/generated/aa-original-sine.bin"','BossSharedSineOffset: dc.l 0')
 if name=='kai':
  text=text.replace('''        mov #EggSplitY,r0
        cmp/ge r0,r7''','''        mov r14,r0
        add #64,r0
        mov.l @(4,r0),r0
        cmp/ge r0,r7''')
  text=text.replace('''        mov #EggSplitY-1,r0
        cmp/ge r8,r0''','''        mov r14,r0
        add #64,r0
        mov.l @(4,r0),r0
        add #-1,r0
        cmp/ge r8,r0''')
  start=text.index('EggReciprocal:');end=text.index('EggScaleRowBuffer:',start)
  values=[int(n)for line in text[start:end].splitlines()if'dc.l'in line for n in line.split('dc.l')[1].split(',')]
  (OUT/'boss-shared-reciprocal.bin').write_bytes(struct.pack('>'+str(len(values))+'I',*values))
  text=text[:start]+'BossSharedReciprocalOffset: dc.l 0\n        cnop 0,4\n'+text[end:]
  text=text.replace('''        mov.l @(44,r14),r0
        mov.l #EggReciprocal-KVertices,r3
        add r0,r3''','''        mov.l @(56,r14),r0
        mov.l #BossSharedReciprocalOffset,r3
        add r0,r3
        mov.l @r3,r3''')
  # The main-fight sprites occupy the lower screen; keep geometry and
  # sprite ownership at the same cut while sharing their actual workload.
  split=int(os.environ.get('BOSS_KAI_SPLIT_Y','180'));assert split in(112,180)
  text=text.replace('EggSplitY: equ 112',f'EggSplitY: equ {split}')
  if split==180:
   for reg in ('r0','r1'):
    text=text.replace(f'        mov #EggSplitY-1,{reg}',f'        mov #89,{reg}\n        shll {reg}\n        add #1,{reg}')
    text=text.replace(f'        mov #EggSplitY,{reg}',f'        mov #90,{reg}\n        shll {reg}')
 if name=='ssz':
  text=text.replace('''        tst #1,r0
        bf EggScaledRow
        mov r7,r1''','''        tst #1,r0
        bt BossWholeFlipAllowed
        mov #16,r0
        cmp/hs r12,r0
        bf EggScaledRow
BossWholeFlipAllowed:
        mov r7,r1''')
  text=text.replace('''        mov.l @(16,r14),r0
        add r9,r1
        sub r0,r1
        mov.l r1,@(24,r14)''','''        mov.l @(16,r14),r0
        mov r9,r2
        sub r0,r2
        mov.l @(60,r14),r0
        tst #1,r0
        bt BossWholeForwardSource
        add r12,r1
        sub r2,r1
        bra BossWholeSourceReady
        nop
BossWholeForwardSource:
        add r2,r1
BossWholeSourceReady:
        mov.l r1,@(24,r14)''')
  text=text.replace('''        mov r10,r2
        bra EggScaledBlitAlign
        nop
        lits
EggScaledRow:''','''        mov r10,r2
        mov.l @(60,r14),r0
        tst #1,r0
        bt BossWholeForwardCopy
BossWholeMirrorByte:
        add #-1,r11
        mov.b @r11,r0
        mov.b r0,@r1
        add #1,r1
        dt r2
        bf BossWholeMirrorByte
        bra EggScaledNextRow
        nop
BossWholeForwardCopy:
        bra EggScaledBlitAlign
        nop
        lits
EggScaledRow:''')
 if name=='cttz':
  text=text.replace('EggScaledHReady:\n',"""EggScaledHReady:
        mov.w #256,r0
        cmp/eq r0,r4
        bf BossUnitSpanFallback
        mov.l @(36,r14),r2
        cmp/eq r0,r2
        bf BossUnitSpanFallback
        mov r9,r13
        mov.l @(16,r14),r0
        sub r0,r13
        shll8 r13
        mov r7,r1
        shll8 r1
        shll r1
        add r9,r1
        mov.l @r14,r0
        add r0,r1
        mov.l r1,@(48,r14)
        mov r10,r2
        bra BossUnitCopy
        nop
        lits
BossUnitSpanFallback:
""")
  text=text.replace('''        tst r5,r5
        bf BossScaledMirrorReady''','''BossUnitCopy:
        tst r5,r5
        bf BossScaledMirrorReady''')
  text=text.replace('''        mov r3,r0
        add r1,r0
        tst #3,r0
        bt BossScaledMirrorDirect
        bra BossScaledSampleRow
        nop
BossScaledMirrorDirect:''','''BossScaledMirrorDirect:''')
  text=text.replace('''        mov r11,r5
        add #-4,r5
        mov.l @r5,r0
        tst r0,r0''','''        mov r11,r5
        add #-4,r5
        mov r5,r0
        and #3,r0
        tst r0,r0
        bt BossMirrorAlignedLoad
        mov r5,r3
        shlr2 r3
        shll2 r3
        mov.l @(4,r3),r5
        cmp/eq #2,r0
        bt BossMirrorHalf
        cmp/eq #1,r0
        bt BossMirrorOne
        mov.l @r3,r0
        shll16 r0
        shll8 r0
        shlr8 r5
        bra BossMirrorMerge
        nop
BossMirrorOne:
        mov.l @r3,r0
        shll8 r0
        shlr16 r5
        shlr8 r5
        bra BossMirrorMerge
        nop
BossMirrorHalf:
        mov.l @r3,r0
        xtrct r0,r5
        mov r5,r0
        bra BossMirrorLoaded
        nop
BossMirrorMerge:
        or r5,r0
        bra BossMirrorLoaded
        nop
BossMirrorAlignedLoad:
        mov.l @r5,r0
BossMirrorLoaded:
        tst r0,r0''')
 if name=='cttz':
  text=text.replace('''BossIndexedRegularRow:
        mulu.w r1,r12
        sts macl,r11
        mov.l @(32,r14),r0
        add r0,r11''','''BossIndexedRegularRow:
        mov.l @(32,r14),r0
        cmp/pz r0
        bt BossRawContiguousRow
        mov.l #$7FFFFFFF,r5
        and r5,r0
        mov r0,r11
        mov r1,r0
        shll r0
        mov.w @(r0,r11),r0
        extu.w r0,r0
        add r0,r11
        bra BossRawRowReady
        nop
BossRawContiguousRow:
        mulu.w r1,r12
        sts macl,r11
        add r0,r11
BossRawRowReady:''')
  text=text.replace('EggScaledNewRow:\n','''EggScaledNewRow:
        mov.l @(56,r14),r0
        mov.l #BossDirectWordEntry,r5
        add r0,r5
        jsr @r5
        nop
        tst r0,r0
        bt BossDirectWordFallback
        bra EggScaledNextRow
        nop
BossDirectWordFallback:
''')
  text+='\n        include "32x/boss-word-direct.asm"\n'
 if name in('bbz','cttz'):
  if name=='bbz':assert all(report['frame_ids'].get(f'24:{i}')==i for i in range(23,27)),'Inline BBZ Work frames must retain models23..26'
  text+='\n        include "32x/boss-compound-capture.asm"\n'
 if name=='cttz':
  # The prepared master enters only BossParallelDraw. Packet parsing,
  # palette updates and mesh projection are source-CPU responsibilities.
  a=text.index('EggBankInit:');b=text.index('EggPolygonDraw:',a)
  source=text[a:b]
  aliases=re.findall(r'^([A-Za-z_]\w*):',source,re.M)
  stubs=''.join(label+':\n'for label in aliases)+'        bra KReturn\n        nop\n        lits\n'
  text=text[:a]+'        if EggMasterMode=0\n'+source+'        else\n'+stubs+'        endc\n'+text[b:]
  a=text.index('EggMeshTransform:');b=text.index('EggScaled:',a)
  boundary='        if EggMasterMode=0\n'
  if text[a:b].endswith(boundary):b-=len(boundary)
  source=text[a:b]
  text=text[:a]+'        if EggMasterMode=0\n'+source+'        else\nEggMeshTransform:\n        bra KReturn\n        nop\n        lits\n        cnop 0,4\nBossSharedSineOffset: dc.l 0\nBossSharedMeshOffset: dc.l 0\n        endc\n'+text[b:]
 return text

def append_kernel(name,report):
 shared=(OUT/'sh2.lst').read_text()
 runtime=''
 for key,label,uncached in [('BossCaptureObjectsDoneAddress','CaptureObjectsDone',False),('ObjectCommitted','ObjectCommitted',False),('ObjectCommittedCount','ObjectCommittedCount',False),('ObjectFrame','ObjectFrame',False),('BossPaletteTargetAddress','BossPaletteTarget',True),('EggDecodePoseAddress','SSZDecodePose',False),('EggRingPhaseAddress','RingPhase',True),('EggCameraAddress','CameraOffset',True),('EggModelsAddress','ObjectModels',False),('EggObjectFrameAddress','ObjectFrame',True),('EggObjectCountAddress','ObjectFrameCount',True),('EggPackedFrameAddress','PackedFrame',True),('EggBucketsAddress','ObjectBucketHeads',True),('EggBucketNodesAddress','ObjectBucketNodes',True),('EggBucketsReadyAddress','ObjectBucketsReady',True)]:
  address=int(re.search(r'^([0-9A-F]+)[^\n]*\b'+label+':',shared,re.M)[1],16)+(0x20000000 if uncached else 0)
  runtime+=f'{key}: equ ${address:08X}\n'
 for key,label in [('BossParticlePoolAddress','StageMaskSpace'),('BossCacheFirstBaseAddress','SSZCacheFirstBase'),('BossCacheFirstBytesAddress','SSZCacheFirstBytes'),('BossCacheCapacityAddress','SSZCacheCapacity'),('BossCacheCountAddress','SSZCachedCount'),('BossCacheEndAddress','SSZCachedEnd'),('BossCacheFirstEndAddress','SSZCacheFirstEnd')]:
  match=re.search(r'^([0-9A-F]+)[^\n]*\b'+label+':',shared,re.M)
  if match:runtime+=f'{key}: equ ${int(match[1],16):08X}\n'
 address=int(re.search(r'^([0-9A-F]+)[^\n]*\bObjectWorkerStatus:',shared,re.M)[1],16)+0x20000000
 runtime+=f'BossObjectWorkerStatusAddress: equ ${address:08X}\n'
 runtime+=f'BossKaiPacked: equ {int(name=="kai")}\nEggMasterMode: equ 0\nEggSerializeVDP: equ 0\n'
 runtime+=f'BossRowCodec: equ {int(name=="cttz")}\n'
 runtime+=f'BossCaptureCatalogue: equ {int(name=="cttz")}\nBossCaptureBBZ: equ {int(name=="bbz")}\nBossCaptureDynamicParts: equ {10 if name=="bbz"else 7}\n'
 runtime+=f'BossPreparedDraw: equ {int(name in PREPARED_NAMES)}\n'
 runtime+=f'BossResidentCapacity: equ {72768 if name=="cttz" else 64576}\n'
 src=OUT/f'boss-{name}-kernel.asm';rt=OUT/f'boss-{name}-runtime.asm'
 master_source=(ROOT/'32x/egg-master.asm').read_text()
 master_source=master_source.replace('EggMasterWaitBuckets:\n','''EggMasterWaitBuckets:
        mov.l #BossObjectWorkerStatusAddress,r0
        mov.l @r0,r0
''')
 master_source=master_source.replace('        mov.l #EggCameraAddress,r1\n','''        ; Restoration may have had no rectangles. Reset the per-frame union
        ; explicitly before either processor registers this frame's bounds.
        mov.l @(12,r6),r1
        mov.l @(56,r1),r0
        add r1,r0
        mov.l #$20000000,r1
        or r1,r0
        mov #0,r1
        mov.l r1,@(4,r0)
        mov.l #EggCameraAddress,r1
''',1)
 master_source=master_source.replace('        cmp/hs r3,r2\n        bf EggMasterNextRecord', '        cmp/eq r3,r2\n        bt EggMasterNextRecord\n        mov #127,r3\n        cmp/hi r3,r2\n        bt EggMasterNextRecord')
 ready='''        mov.l #EggBucketsReadyAddress,r1
        mov #2,r0
        mov.l r0,@r1
'''
 master_source=master_source.replace(ready,'''        mov.l @(12,r6),r1
        mov.l @(44,r1),r0
        add r1,r0
        mov.w #512,r1
        add r1,r0
        mov.l #$20000000,r1
        or r1,r0
        mov.l r0,@(8,r6)
        mov #0,r1
        mov.l r1,@r0
'''+ready+'''BossMasterJobs:
        mov.l @(8,r6),r1
        mov.l @r1,r0
        cmp/eq #1,r0
        bt BossMasterScaledJob
        mov.l #BossObjectWorkerStatusAddress,r0
        mov.l @r0,r0
        cmp/eq #4,r0
        bt BossMasterJobsDone
        bra BossMasterJobs
        nop
BossMasterScaledJob:
        mov.l @(12,r6),r2
        mov.l @(24,r6),r7
        mov.l #BossParallelMasterOffset,r0
        add r7,r0
        mov.l @r0,r7
        add r2,r7
        jsr @r7
        nop
        mov.l #$24000200,r0
        mov.l @r0,r0
        mov.l @(8,r6),r1
        mov #2,r0
        mov.l r0,@r1
        bra BossMasterJobs
        nop
BossMasterJobsDone:
''')
 master_source=master_source.replace('EggMasterOffset: dc.l 0','EggMasterOffset: dc.l 0\nBossParallelMasterOffset: dc.l 0')
 if name in PREPARED_NAMES:
  master_source=master_source.replace('EggMasterPriority:\n','        bra BossMasterGeometryFinished\n        nop\nEggMasterPriority:\n',1)
  before='''        mov.l @(12,r6),r1
        mov.l @(44,r1),r0
'''
  master_source=master_source.replace(before,'BossMasterGeometryFinished:\n'+before,1)
 master_path=OUT/f'boss-{name}-master.asm';master_path.write_text(master_source)
 src.write_text(specialize(name,report).replace('32x/generated/egg-runtime.asm',f'32x/generated/boss-{name}-runtime.asm').replace('32x/egg-master.asm',str(master_path.relative_to(ROOT)).replace('\\','/')))
 bank=bytearray((OUT/f'boss-{name}-object-bank.bin').read_bytes()[:report['bank_bytes']]);kernels=[];listings=[]
 for master in(0,1):
  rt.write_text(runtime.replace('EggMasterMode: equ 0',f'EggMasterMode: equ {master}'))
  stem=OUT/f'boss-{name}-kernel-{master}'
  result=subprocess.run([str(ROOT/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(src.relative_to(ROOT))+','+str(stem.with_suffix('.bin').relative_to(ROOT))+',,'+str(stem.with_suffix('.lst').relative_to(ROOT))],cwd=ROOT,capture_output=True)
  stem.with_suffix('.log').write_bytes(result.stdout+result.stderr)
  if result.returncode:raise RuntimeError((result.stdout+result.stderr).decode(errors='replace'))
  listing=stem.with_suffix('.lst').read_text();payload=bytearray(stem.with_suffix('.bin').read_bytes());offset=len(bank)
  def label(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)
  struct.pack_into('>I',payload,label('EggBankOffset'),offset)
  kernels.append((offset,payload));listings.append(listing);bank.extend(payload)
 rt.write_text(runtime)
 def label(n,i=0):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listings[i],re.M)[1],16)
 struct.pack_into('>I',bank,kernels[0][0]+label('EggMasterOffset'),kernels[1][0]+label('EggSpecial',1))
 struct.pack_into('>I',bank,kernels[0][0]+label('BossParallelMasterOffset'),kernels[1][0]+label('BossParallelDraw',1))
 if name!='kai':
  particles=len(bank);bank.extend((OUT/'boss-dissolve-tables.bin').read_bytes())
  for i,(offset,payload)in enumerate(kernels):struct.pack_into('>I',bank,offset+label('BossDissolveDataOffset',i),particles)
  report.update(particle_data_offset=particles,particle_pool_bytes=16384,particle_first_cache_bytes=5632,particle_header_workspace_offset=16,particle_rng_workspace_offset=128)
 else:
  field=len(bank);bank.extend((OUT/'kai-field-tables.bin').read_bytes())
  base=int(re.search(r'^([0-9A-F]+)[^\n]*\bBGTexture:',shared,re.M)[1],16)
  for i,(offset,payload)in enumerate(kernels):struct.pack_into('>I',bank,offset+label('KF_DataOffset',i),base+field)
  report['field_data_offset']=field
  if 'KFO_ReciprocalOffset:'in listings[0]:
   reciprocal=len(bank);bank.extend((OUT/'kai-field-reciprocal.bin').read_bytes())
   for i,(offset,payload)in enumerate(kernels):struct.pack_into('>I',bank,offset+label('KFO_ReciprocalOffset',i),base+reciprocal)
   report['field_reciprocal_offset']=reciprocal
 if name in('kai','cttz'):
  base=int(re.search(r'^([0-9A-F]+)[^\n]*\bBGTexture:',shared,re.M)[1],16)
  bank.extend(bytes(-len(bank)%4))
  reciprocal=len(bank);bank.extend((OUT/'boss-shared-reciprocal.bin').read_bytes())
  for i,(offset,payload)in enumerate(kernels):struct.pack_into('>I',bank,offset+label('BossSharedReciprocalOffset',i),base+reciprocal)
  report['shared_reciprocal_offset']=reciprocal
 if name=='cttz':
  direct_word=base+kernels[0][0]+label('BossDirectWordShared',0)
  for i,(offset,payload)in enumerate(kernels):struct.pack_into('>I',bank,offset+label('BossDirectWordAddress',i),direct_word)
  shared_row=base+kernels[0][0]+label('BossRowSharedDecode',0)
  for i,(offset,payload)in enumerate(kernels):struct.pack_into('>I',bank,offset+label('BossSharedRowDecodeOffset',i),shared_row)
  sine=len(bank);bank.extend((OUT/'aa-original-sine.bin').read_bytes())
  mesh=len(bank);bank.extend((OUT/'boss-cttz-meshes.bin').read_bytes())
  for i,(offset,payload)in enumerate(kernels):
   struct.pack_into('>I',bank,offset+label('BossSharedSineOffset',i),base+sine)
   struct.pack_into('>I',bank,offset+label('BossSharedMeshOffset',i),base+mesh)
  report.update(shared_sine_offset=sine,shared_mesh_offset=mesh)
  catalog=len(bank);bank.extend((OUT/'boss-cttz-compounds.bin').read_bytes())
  struct.pack_into('>I',bank,kernels[0][0]+label('BossCompoundCatalogAddress'),base+catalog)
  report.update(compound_catalog_offset=catalog,compound_catalog_bytes=(OUT/'boss-cttz-compounds.bin').stat().st_size,capture_compound_offset=kernels[0][0]+label('BossCaptureCompounds'))
 if name in('bbz','cttz'):
  if name=='bbz':
   assert all(report['frame_ids'].get(f'24:{i}')==i for i in (0,2,4,6,8)), 'BBZ static suffix models must retain source frame identity'
   retail=(ROOT.parent/'chaotix-master/out/chaotix.32x').read_bytes()
   suffix=retail[0x8b3464-0x880000:0x8b3464-0x880000+32]
   long_list=retail[0x9d21b4-0x700000:0x9d21b4-0x700000+40]
   expected=bytes([0,0,8,1,0,0,6,1,0,0,4,1,0,0,2,1,0,0,2,0,0,0,4,0,0,0,6,0,0,0,8,128,0,0,2,0,0,0,2,1,0,0,4,0,0,0,4,1,0,0,6,0,0,0,6,1,0,0,8,0,0,0,8,1,0,0,0,0,0,0,0,129])
   assert suffix+long_list==expected, 'BBZ retail static lists changed'
   base=int(re.search(r'^([0-9A-F]+)[^\n]*\bBGTexture:',shared,re.M)[1],16)
   catalog=len(bank);bank.extend(suffix+long_list)
   struct.pack_into('>I',bank,kernels[0][0]+label('BossCompoundCatalogAddress'),base+catalog)
   report.update(compound_catalog_offset=catalog,compound_catalog_bytes=72,compound_static_ids=dict(suffix=list(range(8)),pair=8,long_list=9),compound_source_addresses=['0x8b3464','0x9d21b4','0x9d21d4'])
  struct.pack_into('>I',bank,64,kernels[0][0]+label('BossCaptureCompounds'))
  report['capture_compound_offset']=kernels[0][0]+label('BossCaptureCompounds')
 bank.extend(bytes(-len(bank)%4))
 color_map=len(bank);bank.extend(bytes(report['source_color_map'][str(i)]for i in range(256)))
 blank=len(bank);bank.extend(bytes(1024));bank.extend(bytes(-len(bank)%4));used=len(bank)
 capacity=72768 if name=='cttz' else 64576
 if used>capacity:raise ValueError((name,'Boss resident bank overflow',used))
 struct.pack_into('>9I',bank,28,used,kernels[0][0]+label('EggBankInit'),kernels[0][0]+label('EggSpecial'),kernels[0][0]+label('EggPalette'),blank,color_map,kernels[0][0]+label('EggLZDecode'),kernels[0][0]+label('EggPaletteLast'),kernels[0][0]+label('EggClear'))
 (OUT/f'boss-{name}-object-bank-packed.bin').write_bytes(bank);bank.extend(bytes(capacity-used));(OUT/f'boss-{name}-object-bank.bin').write_bytes(bank)
 report.update(bank_bytes=used,kernel_offsets=[k[0]for k in kernels],kernel_bytes=[len(k[1])for k in kernels],decoded_cache_bytes=22016+capacity-used,normal_first_cache_bytes=22016,palette_shadow_bytes=512,rotation_cache_bytes=6144,palette_states=1)
 (OUT/f'boss-{name}-render-source.json').write_text(json.dumps(report,indent=2)+'\n');return report



