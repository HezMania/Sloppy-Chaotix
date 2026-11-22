"""Matched ROM-only VBlank loop controls; no idle option/state calls."""
import hashlib,json,os,struct,subprocess,sys
from pathlib import Path
from test_32x_sonic import address
R=Path(__file__).resolve().parents[1];source=Path(os.environ['ENGINE_TEST_ROM']);image=bytearray(source.read_bytes());mode=sys.argv[1];assert mode in('short','word')
entry=address('WaitForVBla');assert image[entry:entry+4]==bytes.fromhex('46FC2300');assert image[0x95000:0x95100]==b'\xff'*256
stem=R/f'TEMPfolder/wait-vblank-{mode}-{os.getpid()}'
stem.with_suffix('.asm').write_text(f''' include "Constants.asm"
 include "Variables.asm"
 org $95000
 move.w #$2300,sr
Wait:
 tst.b (v_vbla_routine).w
 bne.{"s"if mode=="short"else"w"} Wait
 rts
''')
p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert p.returncode==0,p.stdout+p.stderr
blob=stem.with_suffix('.bin').read_bytes();image[0x95000:0x95000+len(blob)]=blob;image[entry:entry+6]=struct.pack('>HI',0x4ef9,0x95000);struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
out=R/f'TEMPfolder/{source.stem}-vblank-{mode}-diagnostic.32x';out.write_bytes(image);out.with_suffix('.json').write_text(json.dumps(dict(diagnostic_only=True,mode=mode,source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),sha256=hashlib.sha256(image).hexdigest(),original_entry=hex(entry),wrapper='0x95000',branch='0x95008',wrapper_bytes=blob.hex()),indent=2));print(out)
