"""Exhaust all512 squared canonical nativeRGB pairs against original scalar68000 binary."""
import os,sys,ctypes as C,struct,subprocess,json,hashlib,itertools
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
root=Path(__file__).resolve().parents[1];f=root/'TEMPfolder/aa-fade-equivalence';f.mkdir(exist_ok=True);rom=bytearray(Path(os.environ.get('AA_TEST_ROM',root/'sonic-engine.32x')).read_bytes());source_rom_hash=hashlib.sha256(rom).hexdigest();scalar=(root/'tools/fixtures/aa-fade-original-scalar.bin').read_bytes();assert len(scalar)<=512;assert rom[0x7f200:0x7f200+len(scalar)]==bytes([255])*len(scalar);rom[0x7f200:0x7f200+len(scalar)]=scalar
asm=f""" org $7F400
 movem.l d0-d7/a0-a6,-(sp)
 move.l #${t.address('TTZ_Return'):X},(a0)
 lea ($7F800).l,a3
 movea.l #$7FC00,a4
 suba.l a6,a6
target:
 lea ($7F800).l,a2
current:
 move.w (a3),d0
 lea ($FFFFA800).w,a1
 moveq #63,d1
fill:
 move.w d0,(a1)+
 dbf d1,fill
 bsr.w restore
 lea ($FFFFA800).w,a0
 jsr ($7F200).l
 tst.w d7
 sne ($FFFFF5E8).w
 lea ($FFFFFB00).w,a0
 lea ($FFFFA880).w,a1
 moveq #31,d0
save:
 move.l (a0)+,(a1)+
 dbf d0,save
 bsr.w restore
 lea ($FFFFA800).w,a0
 jsr (${t.address('AA_FadePalette'):X}).l
 tst.w d7
 sne d0
 cmp.b ($FFFFF5E8).w,d0
 bne.w fail
 lea ($FFFFFB00).w,a0
 lea ($FFFFA880).w,a1
 moveq #63,d0
compare:
 move.w (a0)+,d1
 cmp.w (a1)+,d1
 bne.w fail
 dbf d0,compare
 adda.w #64,a6
 move.l a6,($FFFFF5E2).w
 adda.w #128,a2
 cmpa.l a4,a2
 blo.w current
 addq.l #2,a3
 cmpa.l a4,a3
 blo.w target
 ; Once all64 pairs are equal, the confirmation call must return false.
 lea ($FFFFFB00).w,a0
 lea ($FFFFA800).w,a1
 moveq #31,d0
copy:
 move.l (a0)+,(a1)+
 dbf d0,copy
 lea ($FFFFA800).w,a0
 jsr (${t.address('AA_FadePalette'):X}).l
 tst.w d7
 bne.s fail
 move.w #1,($FFFFF5E0).w
 bra.s done
fail:
 move.w #2,($FFFFF5E0).w
 move.l a3,($FFFFF5EA).w
 move.l a2,($FFFFF5EE).w
done:
 movem.l (sp)+,d0-d7/a0-a6
 rts
restore:
 movea.l a2,a0
 lea ($FFFFFB00).w,a1
 moveq #31,d0
restoreloop:
 move.l (a0)+,(a1)+
 dbf d0,restoreloop
 rts
"""
(f/'native-exhaust.asm').write_text(asm);p=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-',f'{f}/native-exhaust.asm,{f}/native-exhaust.bin'],capture_output=True);assert not p.returncode,p.stdout;code=(f/'native-exhaust.bin').read_bytes();assert len(code)<1024;assert rom[0x7f400:0x7f400+len(code)]==bytes([255])*len(code);rom[0x7f400:0x7f400+len(code)]=code
colors=[sum(v<<s for v,s in zip(values,(1,5,9))) for values in itertools.product(range(8),repeat=3)];raw=struct.pack('>512H',*colors);assert rom[0x7f800:0x7fc00]==bytes([255])*1024;rom[0x7f800:0x7fc00]=raw;struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);(f/'native-exhaust.32x').write_bytes(rom);t.ROM=f/'native-exhaust.32x';c=t.core('auto');
for slot in range(0xd000,0xf500,74):t.blank(c,slot)
c.byte(0xf744,1);c.byte(0xffe1,1);c.word(0xf63a,1);c.run(4);o=0xd940;t.long(c,o,0x7f400);c.word(0xf5e0,0);c.buttons.add(8);c.run(1);c.buttons.clear()
for frames in range(1200):
 if c.word(0xf5e0):break
 c.run(1)
status=c.word(0xf5e0);count=c.word(0xf5e2)<<16|c.word(0xf5e4);assert status==1 and count==262144,(status,count,hex(c.word(0xf5ea)<<16|c.word(0xf5ec)),hex(c.word(0xf5ee)<<16|c.word(0xf5f0)))
report={'source_rom_sha256':source_rom_hash,'original_scalar_fixture_sha256':hashlib.sha256(scalar).hexdigest(),'actual_68000_pairs':count,'all_exact':True,'original_scalar_binary_bytes':len(scalar),'boolean_change_flag_equal':True,'all_colors_equal_confirmation_false':True,'video_frames_during_batch':frames};Path(os.environ.get('AA_FADE_PROOF_OUTPUT',root/'32x/generated/test-aa-fade-native-equivalence.json')).write_text(json.dumps(report,indent=2)+'\n');print(report,flush=True);os._exit(0)
