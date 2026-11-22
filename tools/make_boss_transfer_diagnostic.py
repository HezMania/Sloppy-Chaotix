"""Produce clearly marked native object-transfer diagnostic ROM copies only."""
import hashlib,json,os,struct,sys
from pathlib import Path
from test_32x_sonic import address
root=Path(__file__).resolve().parents[1]
source=Path(os.environ['ENGINE_TEST_ROM']);image=bytearray(source.read_bytes());mode=sys.argv[1]
start=address('Mars_SendObjects');end=address('Mars_SendObjectBulk')
needle=bytes.fromhex('4A38FF8D');sites=[];p=start
while (p:=image.find(needle,p,end))>=0:sites.append(p);p+=4
assert len(sites)==2,(sites,image[start:start+20].hex())
if mode=='delta':
 p=sites[1]
 # The count-unchanged dirty branch must bypass BOTH the boss full-pair
 # redirection and the ordinary >=16 FIFO redirection. Count changes retain
 # their unchanged full-pair transaction and reset committed count.
 assert image[p+4:p+6]==bytes.fromhex('6600')
 assert image[p+8:p+12]==bytes.fromhex('0C440010')
 assert image[p+12:p+14]==bytes.fromhex('6400')
 image[p:p+16]=bytes.fromhex('4E71')*8
elif mode=='fifo':
 # Diagnostic used only for new boss encounters>=2 by the caller; Egg is not
 # exercised or adopted. Remove the full-transfer boss override only.
 p=sites[0];assert image[p+4]in(0x66,)
 size=6 if image[p+5]else 8
 image[p:p+size]=bytes.fromhex('4E71')*(size//2)
 q=sites[1];assert image[q+4:q+6]==bytes.fromhex('6600')
 image[q:q+8]=bytes.fromhex('4E71')*4
else:raise ValueError(mode)
struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
out=root/f'TEMPfolder/{source.stem}-transfer-{mode}-diagnostic.32x';out.write_bytes(image)
report=dict(diagnostic_only=True,mode=mode,source=str(source),source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),output_sha256=hashlib.sha256(image).hexdigest(),changed_offset=p,release_source_unchanged=True)
out.with_suffix('.json').write_text(json.dumps(report,indent=2));print(out)
