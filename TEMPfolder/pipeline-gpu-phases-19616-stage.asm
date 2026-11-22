 org $0603F400
; Experimental boss-only frame ownership. All control words use uncached SDRAM.
; Native commands reserve before transferring payload; the final even packet
; commits it. READY never authorizes a flip: ARM validates full epoch/ticket.
BP_Enable: equ 0
BP_Epoch: equ 4
BP_BindTicket: equ 8
BP_Expected: equ 12
BP_Binding: equ 16
BP_Pending: equ 20
BP_Ticket: equ 24
BP_Active: equ 28
BP_ActiveTicket: equ 32
BP_ActiveEpoch: equ 36
BP_Ready: equ 40
BP_Arm: equ 44
BP_LastArmed: equ 48
BP_LastCaptured: equ 52
BP_CapturedValid: equ 56
BP_Descriptor: equ 60
BP_Hud: equ 76
BP_Stage: equ 88
BP_ReadyBank: equ 92


BossPipeState: equ $603BFC0

PackedFrame: equ $6002600

HudFrame: equ $6002768

StageFrame: equ $6002758

CaptureObjects: equ $60372F8

CollectWallMasks: equ $603D2F8

StageMaskSpace: equ $6011CE0
D_BossPipeRead_BossPipeRead:
        mov.l #$20000000+BossPipeState,r1
        mov.l @r1,r0
        tst r0,r0
        bt D_BossPipeRead_BP_ReadLegacy
        mov.l @(BP_Pending,r1),r0
        tst r0,r0
        bt D_BossPipeRead_BP_ReadWait
        sts.l pr,@-r15
        mov r1,r3
        add #BP_Descriptor,r3
        mov.l #PackedFrame,r4
        mov #4,r5
D_BossPipeRead_BP_ReadPose:
        mov.l @r3+,r0
        mov.l r0,@r4
        add #4,r4
        dt r5
        bf D_BossPipeRead_BP_ReadPose
        mov.l #HudFrame,r4
        mov #3,r5
D_BossPipeRead_BP_ReadHud:
        mov.l @r3+,r0
        mov.l r0,@r4
        add #4,r4
        dt r5
        bf D_BossPipeRead_BP_ReadHud
        mov.l @r3,r0
        mov.l #StageFrame,r4
        mov.l r0,@r4
        mov.l @(BP_Ticket,r1),r0
        mov.l r0,@(BP_ActiveTicket,r1)
        mov.l @(BP_Epoch,r1),r0
        mov.l r0,@(BP_ActiveEpoch,r1)
        mov #1,r0
        mov.l r0,@(BP_Active,r1)
        mov.l #PackedFrame+8,r4
        mov.w @r4,r14
        extu.w r14,r14
        mov.l #CaptureObjects,r0
        jsr @r0
        nop
        mov.l #CollectWallMasks,r0
        jsr @r0
        nop
        mov.l #$20000000+BossPipeState,r1
        mov #0,r0
        mov.l r0,@(BP_Pending,r1)
        mov.l #$603BF60,r0
        jsr @r0
        nop
 mov.l r0,@-r15
 mov.l r2,@-r15
 mov.l #$FFFFFE80,r2
 mov.w #$A527,r0
 mov.w r0,@r2
 mov.l @r15+,r2
 mov.l @r15+,r0
 sts.l pr,@-r15
 mov.l r0,@-r15
 mov #8,r0
 bsr DiagLog
 nop
 mov.l @r15+,r0
 lds.l @r15+,pr

        lds.l @r15+,pr
        rts
        mov #1,r0
D_BossPipeRead_BP_ReadWait:
        rts
        mov #2,r0
D_BossPipeRead_BP_ReadLegacy:
        rts
        mov #0,r0
        lits

; Explicit READY/ARM gate replaces only the experimental boss path.

D_BossPipeFinish_BossPipeFinish:
        mov.l #$20000000+BossPipeState,r1
        mov.l @(BP_Active,r1),r0
        tst r0,r0
        bt D_BossPipeFinish_BP_ReadLegacy
        mov r13,r0
        xor #1,r0
        mov r1,r2
        add #BP_ReadyBank,r2
        mov.l r0,@r2
        mov #1,r0
        mov.l r0,@(BP_Ready,r1)
 sts.l pr,@-r15
 mov.l r0,@-r15
 mov #12,r0
 bsr DiagLog
 nop
 mov.l @r15+,r0
 lds.l @r15+,pr
D_BossPipeFinish_BP_WaitArm:
        mov.l @r1,r0
        tst r0,r0
        bt D_BossPipeFinish_BP_Cancel
        mov.l @(BP_Epoch,r1),r0
        mov.l @(BP_ActiveEpoch,r1),r2
        cmp/eq r2,r0
        bf D_BossPipeFinish_BP_Cancel
        mov.l @(BP_Arm,r1),r0
        tst r0,r0
        bt D_BossPipeFinish_BP_WaitArm
        mov.l #$2000410A,r2
D_BossPipeFinish_BP_WaitActive:
        mov.l @(BP_Arm,r1),r0 ; alternate poll address, ownership unchanged
        mov.b @r2,r0
        tst #$80,r0
        bf D_BossPipeFinish_BP_WaitActive
        mov #2,r0
        mov.l r0,@(BP_Ready,r1)
        rts
        mov #1,r0
D_BossPipeFinish_BP_Cancel:
        mov #0,r0
        mov.l r0,@(BP_Active,r1)
        mov.l r0,@(BP_Ready,r1)
        rts
        mov #-1,r0
        lits


D_BossPipeFinish_BP_ReadLegacy: rts
 mov #0,r0
 lits

DiagLog:
 mov.l r1,@-r15
 mov.l r2,@-r15
 mov.l r3,@-r15
 mov.l r4,@-r15
 mov.l r5,@-r15
 mov r0,r5
 mov.l #$2603F200,r1
 mov.l #$20000000+BossPipeState,r2
 mov.l @(BP_ActiveTicket,r2),r3
 mov r3,r0
 and #15,r0
 shll2 r0
 shll2 r0
 shll r0
 add r0,r1
 mov r5,r0
 cmp/eq #8,r0
 bf DiagKeepPrevious
 mov #-1,r0
 mov.l r0,@(12,r1)
 mov.l r0,@(16,r1)
 mov.l r0,@(20,r1)
 mov #0,r0
 mov.l r0,@(24,r1)
 mov.l r0,@(28,r1)
DiagKeepPrevious:
 mov.l r3,@r1
 mov.l @(BP_ActiveEpoch,r2),r0
 mov.l r0,@(4,r1)
 mov.l #$FFFFFE81,r2
 mov.b @r2,r0
 extu.b r0,r0
 add r5,r1
 mov.l r0,@r1
 mov.l @r15+,r5
 mov.l @r15+,r4
 mov.l @r15+,r3
 mov.l @r15+,r2
 mov.l @r15+,r1
 rts
 nop
 lits

BGTexture: equ $60176E0

ObjectFrameOrigin: equ $6037C5C

ObjectRectCountPointer: equ $602E300

StageObject:
        mov.l #$20000000+PackedFrame,r3
        mov.w @r1,r2
        mov.w @(12,r3),r0
        mov.w #$3FFF,r4
        and r4,r0
        sub r0,r2
        mov.l r2,@(40,r6)
        mov.w @(2,r1),r0
        mov r0,r2
        mov.w @(14,r3),r0
        mov.w #$FFF,r4
        and r4,r0
        sub r0,r2
        mov.l r2,@(44,r6)
        mov.w @(4,r1),r0
        mov r0,r2
        shlr8 r2
        mov #3,r3
        and r3,r2
        mov.l r2,@(28,r6)
        mov.w #$400,r2
        mov.l r2,@(24,r6)
        mov.l #BGTexture,r2
        mov.l @(36,r2),r7
        add r2,r7
        mov.l #ObjectFrameOrigin,r3
        mov.l @r3,r3
        mov.l #$20000000+ObjectRectCountPointer,r4
        mov.l @r4,r4
        bsr StageCall
        nop
        tst r1,r1
        bt StageObjectDone
        mov.l #$60374C2,r0
        jmp @r0
        nop
StageObjectDone:
        mov.l #$60374E4,r0
        jmp @r0
        nop
        lits

StageCall:
 sts.l pr,@-r15
 mov.l r0,@-r15
 mov.l r1,@-r15
 mov.l r2,@-r15
 mov.l #$FFFFFE80,r1
 mov.w #$A527,r0
 mov.w r0,@r1
 add #1,r1
 mov.b @r1,r0
 extu.b r0,r0
 mov.l r0,@-r15
 mov.l @(4,r15),r2
 mov.l @(8,r15),r1
 mov.l @(12,r15),r0
 jsr @r7
 nop
 mov.l r0,@-r15
 mov.l r1,@-r15
 mov.l r2,@-r15
 mov.l r3,@-r15
 mov.l r4,@-r15
 mov.l r5,@-r15
 mov.l @(36,r15),r0
 extu.b r0,r0
 mov #38,r1
 cmp/hs r1,r0
 bf StageSkip
 mov #42,r1
 cmp/hi r1,r0
 bt StageSkip
 mov.l #$FFFFFE81,r1
 mov.b @r1,r2
 extu.b r2,r2
 mov.l @(24,r15),r0
 sub r0,r2
 mov r2,r0
 and #255,r0
 mov r0,r2
 mov.l #$20000000+BossPipeState,r1
 mov.l @(32,r1),r0
 and #15,r0
 shll2 r0
 shll2 r0
 shll r0
 mov.l #$2603F200,r1
 add r0,r1
 mov.l @(24,r1),r0
 add r2,r0
 mov.l r0,@(24,r1)
 mov.l @(28,r1),r0
 add #1,r0
 mov.l r0,@(28,r1)
StageSkip:
 mov.l @r15+,r5
 mov.l @r15+,r4
 mov.l @r15+,r3
 mov.l @r15+,r2
 mov.l @r15+,r1
 mov.l @r15+,r0
 add #16,r15
 lds.l @r15+,pr
 rts
 nop
 lits
