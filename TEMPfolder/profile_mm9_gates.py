import os,sys,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');from test_32x_sonic import address
base=Path(os.environ['MM_TEST_ROM']).read_bytes()
for key,length in [('MM_AnimateEarly',8),('MM_Deform',8),('BBZ_StreamPackedRow',10),('BBZ_StreamTileColumn',8),('MM_PaletteCycle',8)]:
 image=bytearray(base);at=address(key);code=' org $7FC00\n tst.b ($FFFFF5BF).w\n beq.s original\n rts\noriginal:\n'
 if key=='MM_AnimateEarly':code+=f' tst.b ($FFFFFF9F).w\n bne.s ready\n jmp (${at+6+struct.unpack_from(">h",image,at+6)[0]:X}).l\nready:\n'
 elif key=='MM_Deform':code+=f' jsr (${address("MM_GetScenery"):X}).l\n jsr (${address("MM_InitScenery"):X}).l\n'
 else:
  # Selected prefixes contain no PC-relative instruction.
  code+=' dc.b '+','.join(f'${v:02X}'for v in image[at:at+length])+'\n'
 code+=f' jmp (${at+length:X}).l\n';name='TEMPfolder/mm9-gate-'+key;Path(name+'.asm').write_text(code)
 p=subprocess.run(['asm68k.exe','/p','/o','ae-',name+'.asm,'+name+'.bin'],capture_output=True);assert not p.returncode,p.stdout
 raw=Path(name+'.bin').read_bytes();assert image[0x7fc00:0x7fc00+len(raw)]==b'\xff'*len(raw);image[0x7fc00:0x7fc00+len(raw)]=raw;struct.pack_into('>HI',image,at,0x4ef9,0x7fc00);struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);Path(name+'.32x').write_bytes(image)
