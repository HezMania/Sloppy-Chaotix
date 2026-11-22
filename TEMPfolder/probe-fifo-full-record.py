"""ROM-only diagnostic: full FIFO packets do not need sparse-pair tracking."""
import sys,struct,subprocess,hashlib,os
from pathlib import Path
sys.path.insert(0,str(Path('tools').resolve()))
from test_32x_sonic import address
p=Path(os.environ.get('BOSS_FULL_RECORD_SOURCE','TEMPfolder/boss-md400-atomic.32x'));image=bytearray(p.read_bytes())
at=address('BPN_RecordExact');end=address('BPN_ColdEntry')
source=f''' org ${at:X}
 move.w sr,-(sp)
 move.l d0,(a2)
 move.w d2,4(a2)
 move.w #1,($FFFFF594).w
 move.l #-1,($FFFFCFD0).w
 move.l #-1,($FFFFCFD4).w
 move.w (sp)+,ccr
 cmpi.w #16,($FFFFF590).w
 bhs.s done
 andi #$10,ccr
 ori #8,ccr
done:rts
'''
minimal='--minimal' in sys.argv
if minimal:
 source=source.replace(' move.w #1,($FFFFF594).w\n move.l #-1,($FFFFCFD0).w\n move.l #-1,($FFFFCFD4).w\n','')
variant='boss-fifo-minimal-record'if minimal else'boss-fifo-full-record'
stem=Path('TEMPfolder')/(variant+'-'+hashlib.sha256(p.read_bytes()).hexdigest()[:8]);stem.with_suffix('.asm').write_text(source)
q=subprocess.run(['asm68k.exe','/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
assert q.returncode==0,q.stdout+q.stderr
code=stem.with_suffix('.bin').read_bytes();assert len(code)<=end-at
image[at:at+len(code)]=code
struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
stem.with_suffix('.32x').write_bytes(image)
print(hashlib.sha256(image).hexdigest(),len(code),end-at)
