from pathlib import Path
p=Path('tools/verify_combi_seamless_music.py');s=p.read_text().replace("assert rom[0x200:0x80000]==before[0x200:0x80000]and rom[0x9e978:]==before[0x9e978:],'Music-only rebuild changed game code/assets'", "driver=addr('S3K_DriverImage');music_ptrs=driver+0x1735;music_ptr_end=music_ptrs+0x1c*2\nassert rom[0x200:music_ptrs]==before[0x200:music_ptrs]and rom[music_ptr_end:0x80000]==before[music_ptr_end:0x80000]and rom[0x9e978:]==before[0x9e978:],'Music-only rebuild changed game code/assets outside music pointer table'")
p.write_text(s)
