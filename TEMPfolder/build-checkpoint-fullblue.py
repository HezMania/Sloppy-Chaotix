import sys,json,subprocess,struct
from pathlib import Path
sys.path.insert(0,'tools')
r=Path.cwd();o=r/'TEMPfolder/checkpoint-fullblue';o.mkdir(exist_ok=True)
s=(r/'tools/build_32x_objects.py').read_text()
a="""    checkpoint={name:primitive(crop('Checkpoint',x,y,w,h)) for name,x,y,w,h in (('pole',0,0,16,48),('blue',16,0,16,16),('yellow',16,16,16,16),('red',16,32,16,16))}
    models[13]=[(-8,-28,checkpoint['pole'],0),(-8,-44,checkpoint['blue'],0)]"""
b="""    pole=crop('Checkpoint',0,0,16,48);blue=crop('Checkpoint',16,0,16,16)
    fullblue=primitive(blue+pole)
    checkpoint={'blue_full':fullblue,'pole':len(primitives)}
    primitives.append((primitives[fullblue][0]+256,16,48))
    checkpoint.update({name:primitive(crop('Checkpoint',16,y,16,16)) for name,y in (('yellow',16),('red',32))})
    models[13]=[(-8,-44,checkpoint['blue_full'],0)]"""
assert a in s
s=s.replace(a,b);(o/'generator.py').write_text(s)
ns={};exec(compile(s,'TEMPgenerator','exec'),ns)
rep=json.loads((r/'32x/generated/object-frame-report.json').read_text());ns['build_objects'](r,o,[x for x in rep['palette_slots'] if x not in range(96,100)])
s=(r/'32x/sh2.asm').read_text()
for f in ('object-frames.asm','object-pixels.bin'):s=s.replace('32x/generated/'+f,'TEMPfolder/checkpoint-fullblue/'+f)
# Snapshot mutable root-owned includes before assembling.
for f in ('shield-mask.asm','checker-span.asm','objects-sh2.asm'):
 (o/f).write_bytes((r/'32x'/f).read_bytes());s=s.replace('32x/'+f,'TEMPfolder/checkpoint-fullblue/'+f)
(o/'sh2.asm').write_text(s)
p=subprocess.run([str(r/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+','TEMPfolder/checkpoint-fullblue/sh2.asm,TEMPfolder/checkpoint-fullblue/sh2.bin,,TEMPfolder/checkpoint-fullblue/sh2.lst'],capture_output=True)
print(p.stdout.decode(errors='replace'));assert p.returncode==0
shader=(o/'sh2.bin').read_bytes();assert len(shader)<=258048
rom=bytearray((r/'TEMPfolder/mm-release48.32x').read_bytes());rom[0xa0000:0xa0000+len(shader)]=shader
struct.pack_into('>I',rom,0x3dc,len(shader));struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
(o/'test.32x').write_bytes(rom);print('PAYLOAD',len(shader))
