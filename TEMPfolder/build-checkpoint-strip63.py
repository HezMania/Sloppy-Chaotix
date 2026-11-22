from pathlib import Path
import json,re,struct,subprocess
r=Path.cwd();o=r/'TEMPfolder/checkpoint-strip63';o.mkdir(exist_ok=True)
rep=json.loads((r/'32x/generated/object-frame-report.json').read_text());off,w,h=rep['primitives'][rep['checkpoint_primitives']['blue_full']];pix=(r/'32x/generated/object-pixels.bin').read_bytes()[off:off+w*h]
assert all(not pix[y*16+x] for y in range(16,36)for x in(*range(4),*range(12,16)))
s=(r/'32x/sh2.asm').read_text()
for path in re.findall(r'include "(32x/[^"\n]+\.asm)"',s):
 if '/generated/' in path:continue
 target=o/Path(path).name;target.write_bytes((r/path).read_bytes());s=s.replace(path,str(target.relative_to(r)).replace('\\','/'))
base=(o/'object-unmasked.asm').read_text();code='''
        mov.l #ObjectPixels+OFFSET,r0
        cmp/eq r7,r0
        bf CheckpointStripFallback
        mov r8,r0
        tst #3,r0
        bf CheckpointStripFallback
        bra CheckpointStripTop
        nop
CheckpointStripFallback:
'''.replace('OFFSET',str(off))
extra='\nCheckpointStripTop:\n        mov #16,r4\n'
for label,n,center in [('Top',16,False),('Stem',20,True),('Bottom',28,False)]:
 if label!='Top':extra+=f'        mov #{n},r4\n'
 extra+=f'CheckpointStrip{label}Row:\n'
 if center:extra+='        add #4,r7\n        add #4,r8\n'
 for x in range(2 if center else 4):extra+=f'        mov.l @r7+,r0\n        mov.l r0,@({x*4},r8)\n'
 if center:extra+='        add #4,r7\n        add #-4,r8\n'
 extra+=f'        mov.w #512,r0\n        add r0,r8\n        dt r4\n        bf CheckpointStrip{label}Row\n'
extra+='        rts\n        mov #1,r0\n        lits\n'
for n in('control','strip'):
 z=base
 if n=='strip':z=z.replace('        mov.w #256,r1','        mov #1,r1\n        shll8 r1').replace('UnmaskedSourceReady:\n','UnmaskedSourceReady:\n'+code).replace('        include "32x/clipped-object.asm"',extra+'\n        include "32x/clipped-object.asm"')
 
 if n=='strip':
  i=0
  while '        bf UnmaskedReject\n' in z:
   z=z.replace('        bf UnmaskedReject\n',f'        bt CkRejectSkip{i}\n        bra UnmaskedReject\n        nop\nCkRejectSkip{i}:\n',1);i+=1
 target=o/(n+'-unmasked.asm');target.write_text(z);asm=s.replace('TEMPfolder/checkpoint-strip63/object-unmasked.asm','TEMPfolder/checkpoint-strip63/'+target.name);(o/(n+'.asm')).write_text(asm)
 p=subprocess.run([str(r/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',f'TEMPfolder/checkpoint-strip63/{n}.asm,TEMPfolder/checkpoint-strip63/{n}.bin,,TEMPfolder/checkpoint-strip63/{n}.lst'],capture_output=True);assert p.returncode==0,p.stdout
 sh=(o/(n+'.bin')).read_bytes();assert len(sh)<=258048,len(sh)
 rom=bytearray((r/'TEMPfolder/mm-release63.32x').read_bytes());oldlen=struct.unpack_from('>I',rom,0x3dc)[0];print(n,len(sh),'same63',rom[0xa0000:0xa0000+oldlen]==sh);rom[0xa0000:0xa0000+len(sh)]=sh;struct.pack_into('>I',rom,0x3dc,len(sh));struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);(o/(n+'.32x')).write_bytes(rom)
