"""Select stages at a native simulation boundary, never mid-publisher."""
import struct

REQUEST_CALLBACK=0xF5E6  # Beyond the38-byte motion hook, below v_gamemode F600.

def request_stage(core, stage, *, encounter=None):
    """Request without advancing emulation; optional encounter changes atomically.

    Live requests execute as one native object callback. Nonzero stages use
    the game's World_ApplyPending transaction; stage zero uses Revision1's
    early restart check. Neither changes a publisher already in flight.
    """
    core.word(0xff00,0)
    core.byte(0xffcd,0)
    if core.byte(0xf600)==12:
        original=core.word(0xd000)<<16|core.word(0xd002)
        assert original and (original&0xFFFFFF)!=0xFF0000+REQUEST_CALLBACK,'Stage request has no free native callback owner'
        code=bytearray(struct.pack('>HI',0x20BC,original)) # restore callback
        if encounter is not None:code.extend(struct.pack('>HHH',0x11FC,encounter,0xFF8D))
        code.extend(struct.pack('>HHH',0x31FC,stage,0xFF00 if stage else 0xFE10))
        code.extend(struct.pack('>HHHH',0x31FC,1,0xFE02,0x4E75))
        assert REQUEST_CALLBACK+len(code)<=0xF600
        for i,value in enumerate(code):core.byte(REQUEST_CALLBACK+i,value)
        core.word(0xd000,0xFF);core.word(0xd002,REQUEST_CALLBACK)
    else:
        # No live gameplay publisher can observe these pre-level changes.
        if encounter is not None:core.byte(0xff8d,encounter)
        core.word(0xfe10,stage);core.word(0xfe02,1)

def enter_stage(core, stage, *, encounter=None):
    request_stage(core,stage,encounter=encounter)
    core.run(480)
    assert core.byte(0xf600)==12 and core.word(0xfe10)==stage
