import os,sys
from pathlib import Path
sys.path.insert(0,'tools')
source=Path('tools/test_boss_encounter_entry.py').read_text()
source=source.replace("assert c.byte(0xf600)==12 and c.byte(0xff8d)==encounter",'''if not (c.byte(0xf600)==12 and c.byte(0xff8d)==encounter):
        import ctypes as C
        c.dll.retro_serialize_size.restype=C.c_size_t
        size=c.dll.retro_serialize_size();buffer=C.create_string_buffer(size)
        assert c.dll.retro_serialize(buffer,size)
        raw=buffer.raw
        Path('TEMPfolder/kai-entry-failure.state').write_bytes(raw)
        Path('TEMPfolder/kai-entry-failure-ram.bin').write_bytes(bytes(c.byte(i)for i in range(65536)))
        print('ENTRY_FAILURE',hex(c.byte(0xf600)),hex(c.byte(0xff8d)),hex(c.word(0xfe10)),hex(struct.unpack_from('<I',raw,81)[0]),[hex(struct.unpack_from('<I',raw,17+i*4)[0])for i in range(16)],flush=True)
        for extra in range(8):
            c.run(120);assert c.dll.retro_serialize(buffer,size);raw=buffer.raw
            print('PROGRESS',extra,hex(c.byte(0xf600)),hex(struct.unpack_from('<I',raw,81)[0]),hex(struct.unpack_from('<I',raw,17+13*4)[0]),flush=True)
        c.save_frame(str(Path('TEMPfolder/kai-entry-failure.png').resolve()))
        raise AssertionError('Kai entry failed before measurement')''')
sys.argv=['tools/test_boss_encounter_entry.py','7','0','600']
exec(compile(source,'tools/test_boss_encounter_entry.py','exec'),{'__name__':'__main__','__file__':str(Path('tools/test_boss_encounter_entry.py').resolve())})
