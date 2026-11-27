"""ROM-only bounded callback READY-token probe; production source untouched."""
import os,struct,subprocess,hashlib,json
from pathlib import Path
from test_32x_sonic import address
R=Path(__file__).resolve().parents[1]
def patch(raw):
 image=bytearray(raw);base=0x95400;assert image[0x95000:0x95800]==b'\xff'*0x800
 target=address('CB_ExecuteObjectsBounded');stolen=bytes.fromhex('48b80080a274')
 sites=[x for x in range(target,target+0x100,2)if image[x:x+6]==stolen];assert len(sites)==4,sites
 asm=f''' org ${base:X}
 movem.w d7,($FFFFA274).w
 move.w sr,-(sp)
 cmpi.b #1,($FFFF7D79).l
 bne.s done
 cmpi.w #$4250,($FFFFF5AA).w
 bne.s done
 cmpi.w #2,($FFFF7B82).l
 bne.s done
 cmpi.w #$7000,($A1512A).l
 blo.s done
 cmpi.w #$700F,($A1512A).l
 bhi.s done
 jsr (${address('BPN_ServiceReady'):X}).l
done:
 move.w (sp)+,sr
 rts
'''
 stem=R/'TEMPfolder/boss-callback-ready-token-helper';stem.with_suffix('.asm').write_text(asm)
 r=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert r.returncode==0 and 'Error'not in r.stdout,r.stdout+r.stderr
 code=stem.with_suffix('.bin').read_bytes();assert len(code)<0x400
 image[base:base+len(code)]=code
 for at in sites:image[at:at+6]=struct.pack('>HI',0x4eb9,base)
 struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 return bytes(image),sites
if __name__=='__main__':
 src=Path(os.environ['ENGINE_TEST_ROM']);data,sites=patch(src.read_bytes());out=R/'TEMPfolder/boss-callback-ready-token-control.32x';out.write_bytes(data)
 print(json.dumps(dict(rom=str(out),sha256=hashlib.sha256(data).hexdigest(),base_sha256=hashlib.sha256(src.read_bytes()).hexdigest(),sites=[hex(x)for x in sites],helper='0x95400',production_source_changed=False)))
