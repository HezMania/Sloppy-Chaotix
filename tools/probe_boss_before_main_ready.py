"""ROM-only pre-main-capture READY service control; no production source edits."""
import os,struct,subprocess,hashlib,json
from pathlib import Path
from test_32x_sonic import address
ROOT=Path(__file__).resolve().parents[1]
def patch(image):
 image=bytearray(image);base=0x95400
 assert image[base:base+0x800]==b'\xff'*0x800
 start=address('BPN_EndUpdate');needle=struct.pack('>HI',0x4eb9,address('CBMD_MainCapture'))
 sites=[a for a in range(start,start+100,2)if image[a:a+6]==needle];assert len(sites)==1,sites
 source=f''' org ${base:X}
 move.w sr,-(sp)
 movem.l d0-d7/a0-a6,-(sp)
 jsr (${address('BPN_MainCaptureEnabled'):X}).l
 bne.s skip
 jsr (${address('BPN_ServiceReady'):X}).l
skip:
 movem.l (sp)+,d0-d7/a0-a6
 move.w (sp)+,ccr
 jmp (${address('CBMD_MainCapture'):X}).l
'''
 stem=ROOT/'TEMPfolder/boss-before-main-ready-helper';stem.with_suffix('.asm').write_text(source)
 r=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert r.returncode==0 and 'Error'not in r.stdout,r.stdout+r.stderr
 code=stem.with_suffix('.bin').read_bytes();assert len(code)<0x400
 image[base:base+len(code)]=code;image[sites[0]:sites[0]+6]=struct.pack('>HI',0x4eb9,base)
 struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 return bytes(image)
if __name__=='__main__':
 src=Path(os.environ['ENGINE_TEST_ROM']);data=patch(src.read_bytes());out=ROOT/'TEMPfolder/boss-before-main-ready-control.32x';out.write_bytes(data)
 print(json.dumps({'rom':str(out),'sha256':hashlib.sha256(data).hexdigest(),'base_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'diagnostic_only':True,'production_source_changed':False}))

