from pathlib import Path
p=Path('TEMPfolder/ssz-no-fake-walls.py');s=p.read_text().replace('em.test_rom=lambda:bytes(rom)',"struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-0x200)//2)+'H',rom[0x200:]))&65535);em.test_rom=lambda:bytes(rom)");p.write_text(s)
