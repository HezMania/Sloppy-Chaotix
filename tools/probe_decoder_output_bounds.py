"""Stop the real SH2 decoder at its first invalid RLE/palette expansion."""
import json,os,re,struct,subprocess,sys
from pathlib import Path
import test_32x_sonic as player
import test_egg_barrier as t
ROOT=t.ROOT;listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
def label(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)
select=''' mov.l r1,@-r15
 mov.l #$0603FC00,r0
 cmp/hs r0,r15
 bf slave_record
 mov.l #$2603F200,r1
 bra selected
 nop
slave_record: mov.l #$2603F240,r1
selected:
'''
source=' org $0603F400\nEntryHook:\n'+select+''' mov.l r8,@r1
 mov.l r2,@(4,r1)
 mov.l r9,@(8,r1)
 mov.l r3,@(12,r1)
 mov.l r4,@(16,r1)
 sts pr,r0
 mov.l r0,@(20,r1)
 mov.l @(24,r1),r0
 add #1,r0
 mov.l r0,@(24,r1)
 mov.l @r15+,r1
 mov r8,r11
 mov r9,r7
 cmp/pz r7
 bt positive_source
 mov.l #$00FFFFFF,r0
 and r0,r7
 mov.l #$06000000,r0
 or r0,r7
positive_source:
 mov.l #SOURCE_READY,r0
 jmp @r0
 nop
 lits
RLEHook:
'''+select+''' cmp/pz r2
 bf bad_rle
 mov.l @r15+,r1
 tst r2,r2
 bf repeat_rle
 tst r12,r12
 bt decoded
 mulu.w r3,r4
 sts macl,r2
 mov.l #RLE_RESUME,r0
 jmp @r0
 nop
repeat_rle: mov.l #RLE_TOKEN,r0
 jmp @r0
 nop
decoded: mov.l #DECODED,r0
 jmp @r0
 nop
bad_rle: mov #1,r0
 bra fail
 nop
 lits
ExpandHook:
'''+select+''' tst r12,r12
 bt bad_palette
 tst r2,r2
 bt bad_palette
 mov.l @r1,r0
 cmp/hi r0,r10
 bf bad_palette
 mov.l @(4,r1),r0
 add r8,r0
 cmp/hi r0,r10
 bt bad_palette
 mov.l @r15+,r1
 add #-1,r11
 mov.b @r11,r0
 extu.b r0,r5
 and #15,r0
 mov.b @(r0,r12),r0
 add #-1,r10
 mov.b r0,@r10
 mov.l #EXPAND_RESUME,r0
 jmp @r0
 nop
bad_palette: mov #2,r0
fail:
 mov.l r0,@(28,r1)
 mov.l r10,@(32,r1)
 mov.l r11,@(36,r1)
 mov.l r12,@(40,r1)
 mov.l r2,@(44,r1)
park:
 mov.l #$20004028,r0
 mov.w @r0,r0
 mov.l #$2000402C,r0
 mov.w @r0,r0
 bra park
 nop
 lits
'''
for i in range(3):source=source.replace(select,select.replace('slave_record',f'slave_record{i}').replace('selected',f'selected{i}'),1)
for key,value in dict(SOURCE_READY=label('SSZSourceAddressReady'),RLE_RESUME=label('SSZRLENext')+12,RLE_TOKEN=label('SSZRLEToken'),DECODED=label('SSZDecodedFinish'),EXPAND_RESUME=label('SSZExpandPairs')+14).items():source=source.replace(key,f'${value:X}')
stem=ROOT/'TEMPfolder/decoder-bound-watch';stem.with_suffix('.asm').write_text(source)
r=subprocess.run([str(ROOT/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(stem.with_suffix('.asm').relative_to(ROOT))+','+str(stem.with_suffix('.bin').relative_to(ROOT))+',,'+str(stem.with_suffix('.lst').relative_to(ROOT))],capture_output=True);assert not r.returncode,r.stdout+r.stderr
helper=stem.with_suffix('.bin').read_bytes();assert len(helper)<0x600,len(helper)
private=stem.with_suffix('.lst').read_text()
def hook(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',private,re.M)[1],16)
patches=[]
for original,new in [('SSZDecodeInto','EntryHook'),('SSZRLENext','RLEHook'),('SSZExpandPairs','ExpandHook')]:
 j=ROOT/f'TEMPfolder/decoder-bound-jump-{original}'
 j.with_suffix('.asm').write_text(f' org ${label(original):X}\n mov.l #${hook(new):X},r0\n jmp @r0\n nop\n lits\n')
 r=subprocess.run([str(ROOT/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(j.with_suffix('.asm').relative_to(ROOT))+','+str(j.with_suffix('.bin').relative_to(ROOT))],capture_output=True);assert not r.returncode,r.stdout+r.stderr
 b=j.with_suffix('.bin').read_bytes();assert len(b)<=14,(original,len(b));patches.append((label(original),b))
base_init=player.emulator.Core.__init__;instance=[]
def init(c,*args,**kwargs):
 image=bytearray(player.emulator.test_rom());image[0xa0000+0x3f200:0xa0000+0x3f280]=bytes(128);image[0xa0000+0x3f400:0xa0000+0x3f400+len(helper)]=helper
 struct.pack_into('>I',image,0x3dc,(0x3f400+len(helper)+3)&~3)
 for at,b in patches:image[0xa0000+at-0x06000000:0xa0000+at-0x06000000+len(b)]=b
 struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 player.emulator.test_rom=lambda:bytes(image);base_init(c,*args,**kwargs);instance.append(c)
player.emulator.Core.__init__=init
if os.environ.get('DECODE_UNSAFE_STAGE')=='1':
 # Reproduce the rejected external-RAM stage mutation only as a negative
 # control. Valid fixtures use the native callback request_stage boundary.
 import test_level_entry
 def unsafe_entry(c,stage,**kwargs):
  c.word(0xff00,0);c.byte(0xffcd,0)
  if kwargs.get('encounter') is not None:c.byte(0xff8d,kwargs['encounter'])
  c.word(0xfe10,stage);c.word(0xfe02,1);c.run(480)
 test_level_entry.enter_stage=unsafe_entry
try:print(json.dumps(player.scenario('auto')),flush=True)
except BaseException:__import__('traceback').print_exc()
finally:
 if instance:
  ch=t.state_chunks(instance[0]);ram=t.swapped(ch[36]);(ROOT/'TEMPfolder/decoder-first-bound-native.bin').write_bytes(bytes(instance[0].byte(i)for i in range(65536)));records=[struct.unpack_from('>12I',ram,a)for a in(0x3f200,0x3f240)]
  result=dict(records=[[hex(v)for v in r]for r in records]);print('DECODER_BOUNDS',json.dumps(result),flush=True)
  (ROOT/'TEMPfolder/decoder-first-bound-failure.json').write_text(json.dumps(result,indent=2)+'\n')
  (ROOT/'TEMPfolder/decoder-first-bound-failure-sh2.bin').write_bytes(ram)
 sys.stdout.flush();sys.stderr.flush();os._exit(0)
