from pathlib import Path
s=Path('tools/test_island_stream.py').read_text().replace('Island','World').replace('island','world').replace('ISLAND_TEST_ROM','WORLD_TEST_ROM').replace('for phase in range(5):','for phase in range(1):').replace('0x700+phase','0x800').replace("f'artunc/World{phase+1}-MD Packed Layout.kos'","'artunc/World1-MD Packed Layout.kos'")
Path('tools/test_world_stream.py').write_text(s)
