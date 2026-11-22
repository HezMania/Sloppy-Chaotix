from pathlib import Path
import json,struct,subprocess
R=Path.cwd();report=json.loads(Path('32x/generated/mm-render-source.json').read_text());bank=Path('32x/generated/mm-object-bank.bin').read_bytes();slot=struct.unpack_from('>I',bank,48)[0];ko=report['gradient_kernel_offset'];src=Path('32x/mm-gradient-kernel.asm').read_text();a=src.index('MMBackdropDraw8:');day=src[a:];stem='MM8'
for label,nextlabel,copy in [('MM8Copy','MM8Uniform','copy'),('MM8UniformPixels','MM8Tail','uniform')]:
 a=day.index(label+':');b=day.index(nextlabel+':',a)
 after='        bra MM8Tail\n        nop\n'if copy=='copy' else''
 text=f'''{label}:
        mov r7,r0
        and #7,r0
        mov r0,r5
        shlr2 r7
        shlr r7
        tst r7,r7
        bt {label}Rest
{label}Four:
'''
 if copy=='copy':
  for n in range(8):text+='        mov.l @r1+,r0\n        mov.l r0,'+('@r2'if n==0 else f'@({n*4},r2)')+'\n'
 else:
  for n in range(8):text+='        mov.l r6,'+('@r2'if n==0 else f'@({n*4},r2)')+'\n'
 text+=f'''        add #32,r2
        dt r7
        bf {label}Four
{label}Rest:
        mov r5,r7
        tst r7,r7
        bt MM8Tail
{label}One:
'''
 text+=('        mov.l @r1+,r0\n        mov.l r0,@r2\n'if copy=='copy' else'        mov.l r6,@r2\n')+f'''        add #4,r2
        dt r7
        bf {label}One
'''+after
 day=day[:a]+text+day[b:]
Path('TEMPfolder/mm-bg-unroll-day.asm').write_text('        org 0\n'+day)
Path('TEMPfolder/mm-bg-unroll-base.asm').write_text(src[:src.index('MMBackdropDraw8:')]+f'MMBackdropDraw8:\n        bra {slot-ko}\n        nop\n')
for n in('mm-bg-unroll-day','mm-bg-unroll-base'):
 p=subprocess.run([str(R/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',f'TEMPfolder/{n}.asm,TEMPfolder/{n}.bin,,TEMPfolder/{n}.lst'],capture_output=True);assert not p.returncode,p.stdout+p.stderr
helper=Path('TEMPfolder/mm-bg-unroll-day.bin').read_bytes();kernel=Path('TEMPfolder/mm-bg-unroll-base.bin').read_bytes();print(slot,ko,len(helper),len(kernel));assert len(helper)<=512
b=bytearray(Path('TEMPfolder/mm-unroll31.32x').read_bytes());b[0x1e5700+slot:0x1e5700+slot+len(helper)]=helper;b[0x1e5700+ko:0x1e5700+ko+len(kernel)]=kernel;struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);Path('TEMPfolder/mm31-bg-unroll8.32x').write_bytes(b)

