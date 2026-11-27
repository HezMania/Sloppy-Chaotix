; Transition-only copies. The master is parked with its bitmap disabled.
SlavePlayerBank:
        mov.l #PlayerBankBeginTransfer,r0
        jmp @r0
        nop
        lits
PlayerBankSegment:
        mov.l @r3+,r4
        tst r4,r4
        bt PlayerBankCopied
        mov.l @r3+,r5
        mov.l @r3+,r6
        cmp/pz r5
        bt PlayerBankCopy
        add r3,r5
PlayerBankCopy:
        mov.l #PlayerBankTransfer,r0
        jmp @r0
        nop
        lits
PlayerBankCopied:
        mov.l #PlayerBankCopiedResident,r0
        jmp @r0
        nop
        lits
PlayerBankCodeEnd:
