"""Original upper/lower three-row layout exchanges in BBZ Levels 3-5."""
import struct

def source_caps(rom,level):
    if level<3:return []
    result=[]
    for table in (0x2bed2a,0x2bf1b6):
        states=[]
        for state in range(2):
            entry=table+(level-3)*4+state*2
            pointer=table+struct.unpack_from('>h',rom,entry)[0]
            states.append(rom[pointer:pointer+192])
        result.append(states)
    return result
