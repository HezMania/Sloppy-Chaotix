"""Capture the actual composite at the two reported Marina Madness viewpoints.

Visual-only fixture: freeze actor motion, set the requested cameras and redraw
real native planes through the assembled level routine. No timing test uses it.
"""
import sys,os,struct,json,subprocess,hashlib,ctypes as C
from pathlib import Path
import test_mm_32x as t
ROOT=Path(__file__).resolve().parents[1];tag=os.environ.get('MM_COMPOSED_CAPTURE_TAG','current');assert tag.replace('-','').isalnum();out=ROOT/'exports/Marina Madness/graphics41-scenes';out.mkdir(exist_ok=True);display=t.address('DisplaySprite');hook=0xfff5c0
asm=f''' org ${hook:X}
 move.l #${display:X},(a0)
 move.w sr,-(sp)
 ori.w #$700,sr
 movem.l d0-d7/a0-a6,-(sp)
 jsr (${t.address('LoadTilesFromStart'):X}).l
 movem.l (sp)+,d0-d7/a0-a6
 move.w (sp)+,sr
 rts
''';(ROOT/'TEMPfolder/mm-scene-redraw.asm').write_text(asm);p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-','TEMPfolder/mm-scene-redraw.asm,TEMPfolder/mm-scene-redraw.bin'],capture_output=True);assert not p.returncode,p.stdout+p.stderr;code=(ROOT/'TEMPfolder/mm-scene-redraw.bin').read_bytes();c=t.core('auto',1,time=2,reset_transition_loader=True);c.byte(0xf744,1)
if os.environ.get('MM_COMPOSED_CLEAN'):c.word(0xfffa,0);t.long(c,0xd04a,0)
for a in range(0xd940,0xf500,74):t.blank(c,a)
for a in(0xd000,0xd4a0,t.address('v_tails_tail')&65535):t.long(c,a,display);c.byte(a+4,4);c.byte(a+0x22,1);c.word(a+0x34,0)
rows=[]
for case,(cx,cy,px,py)in enumerate(((345,1724,497,1772),(740,1636,899,1737))):
 for a,x,y in((0xd000,px,py),(0xd4a0,px+20,py),(t.address('v_tails_tail')&65535,px+20,py)):
  c.word(a+16,x);c.word(a+20,y)
 for a,v in((0xf700,cx),(0xf704,cy),(0xf708,cx),(0xf70c,cy),(0xf616,cy),(0xf618,cy),(0xcc00,(-cx)&65535),(0xcc02,(-cx)&65535)):c.word(a,v)
 for n,v in enumerate(code):c.byte(0xf5c0+n,v)
 t.long(c,0xd000,hook);before=c.word(0xfe04);c.run(32);assert((c.word(0xfe04)-before)&65535)>=30
 path=out/f'engine{tag}-day-scene{case+1}.png';c.save_frame(str(path));c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buffer=C.create_string_buffer(size);assert c.dll.retro_serialize(buffer,size);path.with_suffix('.state').write_bytes(buffer.raw);path.with_suffix('.rgb565').write_bytes(c.frame[0]);rows.append(dict(camera=[cx,cy],player=[px,py],actual_camera=[c.word(0xf700),c.word(0xf704)],capture=str(path),native_palette={str(i):c.word(0xfb00+i*2)for i in(3,17,29,30,31)}));print(rows[-1],flush=True)
(out/f'engine{tag}-scenes.json').write_text(json.dumps(dict(rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),scenes=rows),indent=2)+'\n');sys.stdout.flush();os._exit(0)
