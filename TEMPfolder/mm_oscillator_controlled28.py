import os,sys,struct,subprocess,ctypes as C,json
from pathlib import Path
sys.path.insert(0,'tools');import test_mm_32x as t;import test_sound as em
root=Path.cwd();base=root/'TEMPfolder/mm-sorted28';t.LIST=base.with_suffix('.lst');raw=base.with_suffix('.32x').read_bytes();osc=t.address('OscillateNumDo');kind=sys.argv[1]
asm=f''' org $7F000
 cmpi.w #1,($FFFFA3F0).w
 beq.s proof
 cmpi.w #2,($FFFFA3F0).w
 bne.s original
'''
asm+=(' rts\n'if kind=='skip'else' bra.w original\n')
asm+=f'''original:
 cmpi.b #6,($FFFFD005).w
 jmp (${osc+6:X}).l
proof:
 move.w #$2700,sr
 move.w #2,($FFFFA3F0).w
 move.w #63,($FFFFA3F4).w
loop:
 addq.w #1,($FFFFFE04).w
 jsr (${t.address('ExecuteObjects'):X}).l
 jsr (${t.address('DeformLayers'):X}).l
 jsr (${t.address('ObjPosLoad'):X}).l
 jsr (${t.address('BuildCollisionCandidates'):X}).l
 jsr (${osc:X}).l
 jsr (${t.address('SynchroAnimate'):X}).l
 subq.w #1,($FFFFA3F4).w
 bpl.s loop
 move.w #1,($FFFFA3F2).w
pause:bra.s pause
'''
stem=root/f'TEMPfolder/mm-osc-controlled-{kind}28';stem.with_suffix('.asm').write_text(asm);p=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not p.returncode,p.stdout+p.stderr
b=bytearray(raw);pay=stem.with_suffix('.bin').read_bytes();b[0x7f000:0x7f000+len(pay)]=pay;struct.pack_into('>HI',b,osc,0x4ef9,0x7f000);struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);stem.with_suffix('.32x').write_bytes(b);em.test_rom=lambda:bytes(b);c=em.Core(root/'tools/32x/picodrive_libretro.dll',region='auto');state=(root/'TEMPfolder/mm-osc-common.state').read_bytes();assert c.dll.retro_unserialize(C.create_string_buffer(state),len(state));c.word(0xa3f0,1);c.word(0xa3f2,0)
for n in range(200):
 c.run(1)
 if c.word(0xa3f2):break
assert c.word(0xa3f2)==1,('controlledloopdidnotfinish',kind,c.word(0xfe04),c.word(0xa3f4))
stem.with_suffix('.ram').write_bytes(bytes(c.byte(i)for i in range(65536)));print(kind,'done',c.word(0xfe04),'loops64','video',n+1,flush=True);os._exit(0)

