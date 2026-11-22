import os,sys,struct,subprocess
from pathlib import Path
r=Path.cwd();os.environ['ENGINE_TEST_LISTING']=str(r/'TEMPfolder/mm-unroll31.lst');sys.path.insert(0,'tools');from test_32x_sonic import address
image=bytearray((r/'TEMPfolder/mm-unroll31.32x').read_bytes());load=address('LoadTilesAsYouMove');start=address('VBla_08');demo=address('Demo_Time');consume=address('Mars_ConsumeFrame');assert image[start:start+2]==bytes.fromhex('4eb9')
late=next(p for p in range(demo,demo+30,2) if image[p:p+2]==bytes.fromhex('6100') and p+2+struct.unpack_from('>h',image,p+2)[0]==load)
asm=f''' org $7F400
Early:
 jsr (${consume:X}).l
 cmpi.b #5,($FFFFFE10).w
 bne.s original
 movem.l d0-d7/a0-a6,-(sp)
 movem.l ($FFFFF700).w,d0-d7
 movem.l d0-d7,($FFFFFF10).w
 movem.l ($FFFFF754).w,d0-d1
 movem.l d0-d1,($FFFFFF30).w
 jsr (${load:X}).l
 movem.l (sp)+,d0-d7/a0-a6
original: rts
 org $7F500
Late:
 cmpi.b #5,($FFFFFE10).w
 beq.s done
 jmp (${load:X}).l
done:rts
''';(r/'TEMPfolder/mm-earlystream.asm').write_text(asm);p=subprocess.run([str(r/'asm68k.exe'),'/p','/o','ae-','TEMPfolder/mm-earlystream.asm,TEMPfolder/mm-earlystream.bin'],capture_output=True);assert not p.returncode,p.stdout
blob=(r/'TEMPfolder/mm-earlystream.bin').read_bytes();assert image[0x7f400:0x7f400+len(blob)]==b'\xff'*len(blob);image[0x7f400:0x7f400+len(blob)]=blob
struct.pack_into('>I',image,start+2,0x7f400)
# Existing BSR.w has only signed16bit reach; replace the preceding AnimateLevelGfx JSR plus BSR with JSR early-late wrapper.
assert image[demo:demo+2]==bytes.fromhex('4eb9') and late==demo+6
# Wrapper preserves original AnimateLevelGfx, then tail calls Late.
extra=f''' org $7F600\n jsr (${address('AnimateLevelGfx'):X}).l\n jmp ($7F500).l\n''';(r/'TEMPfolder/mm-earlystream-extra.asm').write_text(extra);p=subprocess.run([str(r/'asm68k.exe'),'/p','/o','ae-','TEMPfolder/mm-earlystream-extra.asm,TEMPfolder/mm-earlystream-extra.bin'],capture_output=True);assert not p.returncode,p.stdout
b=(r/'TEMPfolder/mm-earlystream-extra.bin').read_bytes();assert image[0x7f600:0x7f600+len(b)]==b'\xff'*len(b);image[0x7f600:0x7f600+len(b)]=b
image[demo:demo+10]=struct.pack('>HIHH',0x4eb9,0x7f600,0x4e71,0x4e71)
struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);(r/'TEMPfolder/mm-earlystream.32x').write_bytes(image);print('early streaming prototype ready',hex(start),hex(late))
