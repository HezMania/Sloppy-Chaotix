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


BossPipeState: equ $603C030

PackedFrame: equ $6002600

HudFrame: equ $6002768

StageFrame: equ $6002758

CaptureObjects: equ $60372F8

CollectWallMasks: equ $603D368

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
        mov.l #$603BFD0,r0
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
 rts
 nop
 lits

BGTexture: equ $60176E0

ObjectFrameOrigin: equ $6037C5C

ObjectRectCountPointer: equ $602E300
Word0:
 sts.l pr,@-r15
 mov.l r1,@-r15
 mov.l r2,@-r15
 mov.l r3,@-r15
 mov.l r4,@-r15
 mov.l r5,@-r15
 mov.l #$602718C,r0
 jsr @r0
 nop
 mov.l r0,@-r15
 mov.l #$20000000+BossPipeState,r1
 mov.l @(32,r1),r1
 mov.w #128,r2
 cmp/hs r2,r1
 bf Word0Done
 mov r0,r2
 mov.l @(60,r14),r0
 and #1,r0
 shll r0
 add r2,r0
 shll2 r0
 mov.l #$2603F200,r3
 add r0,r3
 mov.l @r3,r0
 add #1,r0
 mov.l r0,@r3
 tst r2,r2
 bf Word0Done
 mov.w #256,r0
 cmp/eq r0,r4
 bt Word0XOK
 mov.l #$2603F210,r3
 bsr Word0Inc
 nop
Word0XOK:
 mov.l @(36,r14),r2
 mov.w #256,r0
 cmp/eq r0,r2
 bt Word0YOK
 mov.l #$2603F214,r3
 bsr Word0Inc
 nop
Word0YOK:
 mov.l @(16,r14),r0
 cmp/eq r9,r0
 bt Word0LeftOK
 mov.l #$2603F218,r3
 bsr Word0Inc
 nop
Word0LeftOK:
 cmp/eq r10,r12
 bt Word0Done
 mov.l #$2603F21C,r3
 bsr Word0Inc
 nop
Word0Done:
 mov.l @r15+,r0
 mov.l @r15+,r5
 mov.l @r15+,r4
 mov.l @r15+,r3
 mov.l @r15+,r2
 mov.l @r15+,r1
 lds.l @r15+,pr
 rts
 nop
Word0Inc:
 mov.l @r3,r0
 add #1,r0
 mov.l r0,@r3
 rts
 nop
 lits
Word1:
 sts.l pr,@-r15
 mov.l r1,@-r15
 mov.l r2,@-r15
 mov.l r3,@-r15
 mov.l r4,@-r15
 mov.l r5,@-r15
 mov.l #$602718C,r0
 jsr @r0
 nop
 mov.l r0,@-r15
 mov.l #$20000000+BossPipeState,r1
 mov.l @(32,r1),r1
 mov.w #128,r2
 cmp/hs r2,r1
 bf Word1Done
 mov r0,r2
 mov.l @(60,r14),r0
 and #1,r0
 shll r0
 add r2,r0
 shll2 r0
 mov.l #$2603F280,r3
 add r0,r3
 mov.l @r3,r0
 add #1,r0
 mov.l r0,@r3
 tst r2,r2
 bf Word1Done
 mov.w #256,r0
 cmp/eq r0,r4
 bt Word1XOK
 mov.l #$2603F290,r3
 bsr Word1Inc
 nop
Word1XOK:
 mov.l @(36,r14),r2
 mov.w #256,r0
 cmp/eq r0,r2
 bt Word1YOK
 mov.l #$2603F294,r3
 bsr Word1Inc
 nop
Word1YOK:
 mov.l @(16,r14),r0
 cmp/eq r9,r0
 bt Word1LeftOK
 mov.l #$2603F298,r3
 bsr Word1Inc
 nop
Word1LeftOK:
 cmp/eq r10,r12
 bt Word1Done
 mov.l #$2603F29C,r3
 bsr Word1Inc
 nop
Word1Done:
 mov.l @r15+,r0
 mov.l @r15+,r5
 mov.l @r15+,r4
 mov.l @r15+,r3
 mov.l @r15+,r2
 mov.l @r15+,r1
 lds.l @r15+,pr
 rts
 nop
Word1Inc:
 mov.l @r3,r0
 add #1,r0
 mov.l r0,@r3
 rts
 nop
 lits
