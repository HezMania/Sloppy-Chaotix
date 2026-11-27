"""Exclusive diagnostic FF7D80..7DA7; no production or strict observer overlap."""
BEGIN=0x7d80
END=0x7da8
WORK=0x7d84
VERSION=0x7da4
def seed_canaries(core):
    core.word(BEGIN,0xd1a6)
    core.word(END-2,0x5a3c)
def check_canaries(core):
    assert core.word(BEGIN)==0xd1a6 and core.word(END-2)==0x5a3c,'Diagnostic scratch crossed FF7D80..7DA7 bounds'
