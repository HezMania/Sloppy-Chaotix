"""Actual COMM transport proof for explicit boss frame binding/READY/ARM.

Only this fixture suppresses automatic publishing after entry. It uses the real
slave command decoder, immutable frame capture, shaders, FS request and CLUT.
No obsolete-frame predicate or pipeline acceptance check is patched.
"""
import hashlib,json,os,re,struct,subprocess,sys
from pathlib import Path
import test_egg_barrier as t
from test_ring_loss import RenderState
from test_32x_sonic import pack_rom,patch_rom,rom_bytes,wait_mapped_title
ROOT=t.ROOT

def main(name,native_hook=None,rom_transform=None,capture_hook=None):
 encounter,stage={'egg':(1,0x504),'bbz':(2,0x204),'ssz':(3,0x304),'aa':(4,0x404),'cttz':(5,0x604),'final':(6,0x800),'kai':(7,0x800)}[name]
 listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
 def sh(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)-0x06000000
 image=bytearray(t.ROM.read_bytes())
 pack_rom('>HI',image,t.addr('CB_Actor'),0x4ef9,0xffffa300)
 alias=re.search(r'^([0-9A-F]{8})[^\n]*\bCB_SSZPanelActor:',t.LIST.read_text(),re.M)
 if alias:pack_rom('>HI',image,int(alias[1],16),0x4ef9,0xffffa300)
 # Keep boot/title paths executable before test RAM has been installed.
 # Frozen CB_Actor's unused body holds two fixture-only ROM trampolines.
 wrapper=ROOT/'TEMPfolder/boss-pipeline-rom-wrapper'
 publish_at=t.addr('CB_Actor')+8;consume_at=publish_at+64
 original_publish=rom_bytes(image,t.addr('Mars_Publish'),10)
 original_consume=rom_bytes(image,t.addr('Mars_ConsumeFrame'),6)
 wrapper.with_suffix('.asm').write_text(f" org ${publish_at:X}\n tst.b ($FFFF7FFC).l\n bne.s pub_done\n dc.b {','.join('$%02X'%v for v in original_publish)}\n jmp (${t.addr('Mars_Publish')+10:X}).l\npub_done:rts\n org ${consume_at:X}\n tst.b ($FFFF7FFC).l\n bne.s con_done\n dc.b {','.join('$%02X'%v for v in original_consume)}\n jmp (${t.addr('Mars_ConsumeFrame')+6:X}).l\ncon_done:rts\n")
 result=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(wrapper.with_suffix('.asm'))+','+str(wrapper.with_suffix('.bin'))],capture_output=True)
 assert not result.returncode,result.stdout+result.stderr
 body=wrapper.with_suffix('.bin').read_bytes();patch_rom(image,publish_at,body)
 pack_rom('>HI',image,t.addr('Mars_Publish'),0x4ef9,publish_at)
 pack_rom('>HI',image,t.addr('Mars_ConsumeFrame'),0x4ef9,consume_at)
 struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 if rom_transform:image=bytearray(rom_transform(bytes(image)))
 t.em.test_rom=lambda:bytes(image)
 c=t.em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
 stem=ROOT/'TEMPfolder/boss-pipeline-command-hook'
 stem.with_suffix('.asm').write_text(f''' org $FFFFA300
 movem.l d0-d2/a1-a2,-(sp)
 move.w ($A1512A).l,($FFFFA402).w
 move.w ($A15128).l,($FFFFA404).w
 tst.w ($FFFFA400).w
 beq.s done
 clr.w ($FFFFA400).w
 lea ($FFFFA410).w,a1
 lea ($A15120).l,a2
 move.l (a1)+,(a2)+
 move.l (a1)+,(a2)+
 addq.l #4,a1
 addq.l #4,a2
 move.l (a1)+,(a2)+
 move.w ($FFFFA406).w,($A15128).l
 done: movem.l (sp)+,d0-d2/a1-a2
 rts
 org $FFFFA500
 tst.b ($FFFF7FFC).l
 bne.s publish_done
 movem.l d0-d7/a0-a4,-(sp)
 jmp (${t.addr('Mars_Publish')+4:X}).l
 publish_done:rts
 org $FFFFA550
 tst.b ($FFFF7FFC).l
 bne.s consume_done
 cmpi.b #12,($FFFFF600).w
 jmp (${t.addr('Mars_ConsumeFrame')+6:X}).l
 consume_done:rts
''')
 result=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
 assert not result.returncode,result.stdout+result.stderr
 hook=stem.with_suffix('.bin').read_bytes()
 # Install before the first patched publisher can be called.
 c.word(0xa300,0x4e75)
 c.byte(0x7ffc,0)
 c.run(720);wait_mapped_title(c);t.press(c,3);c.run(480)
 c.word(0xa300,0x4e75)
 c.byte(0x7ffc,0)
 c.word(0xff84,1);__import__('test_level_entry').request_stage(c,stage,encounter=encounter)
 live=0
 for _ in range(1800):
  c.word(t.P+0x34,127);c.run(1);live=live+1 if c.byte(0xf600)==12 and c.byte(t.P+5)==2 else 0
  if live==8:break
 assert live==8,(c.byte(0xf600),c.byte(t.P+5),c.word(0xfe10),c.word(0xfe04),c.byte(0x7ffc),c.word(0xa400),c.word(0xa402),c.word(0xa404))
 for i,b in enumerate(hook):c.byte(0xa300+i,b)
 for a in range(0xa400,0xa420):c.byte(a,0)
 c.byte(0x7ffc,0)
 c.byte(0x7ffc,1)
 t.lng(c,t.P,t.addr('TTZ_Return'));t.lng(c,t.Q,t.addr('TTZ_Return'))
 for obj in range(0xd940,0xf500,74):
  for off in range(74):c.byte(obj+off,0)
 t.lng(c,0xd940,t.addr('CB_Actor'))
 state=RenderState(c)
 def snap():
  chunks=t.state_chunks(c);ram=t.swapped(chunks[36]);base=sh('BossPipeState')
  values=struct.unpack_from('>24I',ram,base)
  return ram,values,t.swapped(chunks[38])
 def submit(command,words,expect=None):
  words=list(words)+[0]*(8-len(words))
  for i,v in enumerate(words):c.word(0xa410+i*2,v)
  c.word(0xa406,command);c.word(0xa400,1)
  for _ in range(12):
   c.run(1)
   if not c.word(0xa400) and (expect is None or c.word(0xa402)==expect):return c.word(0xa402)
  raise AssertionError(('command timeout',hex(command),hex(c.word(0xa402)),snap()[1]))
 c.run(3);ram,_,front0=snap();packed=bytes(ram[sh('PackedFrame'):sh('PackedFrame')+16]);hud=bytes(ram[sh('HudFrame'):sh('HudFrame')+8])
 canonical=struct.unpack_from('>H',packed,8)[0]&~0x4001
 epoch=7;ticket=0x1234;bank_id=encounter+8
 submit(0x6021,[epoch,1,bank_id],0x6021)
 submit(0x6025,[ticket,epoch,canonical,0],0x6025)
 submit(0x6021,[epoch+1,1,bank_id])
 assert snap()[1][1]==epoch and snap()[1][4]==1,'Configure overwrote a binding without drain'
 submit(0x6029,[epoch+1],0x6029)
 assert snap()[1][4]==0 and snap()[1][0]==0,'Mid-binding drain retained ownership'
 epoch+=2
 submit(0x6021,[epoch,1,bank_id],0x6021)
 submit(0x6025,[ticket,epoch,canonical,0],0x6025)
 if name=='egg':
  source_pointer=0x02000000+t.addr('Egg_32XBank')
  submit(0x6009,[0x0901,17,source_pointer>>16,source_pointer&65535],0x6009)
 submit(0x6005,[],0x6005)
 submit(0x4001,struct.unpack('>4H',hud),0x4001)
 submit(0x6025,[ticket+1,epoch,canonical,1])
 assert snap()[1][2]==ticket and snap()[1][4]==1,'Second binding overwrote the reserved slot'
 # Source80's independent mutable slot gets a distinct color in the shadow.
 if name!='egg':submit(0x6001,[80,0x7c00,0xc021,0,0,0,0,0],0x6001)
 words=list(struct.unpack('>8H',packed));words[4]=canonical
 if os.environ.get('BOSS_CAPTURE_PENDING_HOLD'):
  assert name in('bbz','ssz','cttz')
  import ctypes as C
  from test_cttz_cache_sh2 import chunks as raw_chunks,swapped as raw_swapped
  def edit_ram(fn):
   c.dll.retro_serialize_size.restype=C.c_size_t
   size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size);assert c.dll.retro_serialize(buf,size)
   image=bytearray(buf.raw);at,amount=raw_chunks(image)[36];memory=bytearray(raw_swapped(image[at:at+amount]));fn(memory)
   image[at:at+amount]=raw_swapped(memory);assert c.dll.retro_unserialize(C.create_string_buffer(bytes(image)),size)
  ram,_,_=snap();bg=sh('BGTexture');callback=struct.unpack_from('>I',ram,bg+64)[0]
  assert callback,('Pending-helper hold requires an active compact-capture helper',name)
  entry=bg+callback
  stolen=ram[entry:entry+12]
  hold=ROOT/'TEMPfolder/compound-pending-hold'
  hold.with_suffix('.asm').write_text(f''' org $0603F200
 mov.l #$2603F6E0,r0
Wait:mov.l @r0,r1
 tst r1,r1
 bt Wait
 dc.b {','.join('$%02X'%v for v in stolen)}
 mov.l #${0x06000000+entry+12:X},r0
 jmp @r0
 nop
 lits
''')
  result=subprocess.run([str(ROOT/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(hold.with_suffix('.asm').relative_to(ROOT))+','+str(hold.with_suffix('.bin').relative_to(ROOT))+',,'+str(hold.with_suffix('.lst').relative_to(ROOT))],cwd=ROOT,capture_output=True)
  assert not result.returncode,result.stdout+result.stderr
  held_code=hold.with_suffix('.bin').read_bytes();assert len(held_code)<0x100
  hold.with_suffix('.asm').write_text(f''' org ${0x06000000+entry:X}
 mov.l #$0603F200,r0
 jmp @r0
 nop
 lits
''')
  result=subprocess.run([str(ROOT/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(hold.with_suffix('.asm').relative_to(ROOT))+','+str(hold.with_suffix('.bin').relative_to(ROOT))+',,'+str(hold.with_suffix('.lst').relative_to(ROOT))],cwd=ROOT,capture_output=True)
  assert not result.returncode,result.stdout+result.stderr
  jump=hold.with_suffix('.bin').read_bytes();assert len(jump)<=12
  def install(memory):
   memory[0x3f200:0x3f200+len(held_code)]=held_code;memory[0x3f6e0:0x3f6e4]=bytes(4);memory[entry:entry+len(jump)]=jump
  edit_ram(install)
 after_submit=capture_hook(locals())if capture_hook else None
 before=state.sample()[0];submit(canonical,words)
 if after_submit:after_submit()
 if os.environ.get('BOSS_CAPTURE_PENDING_HOLD'):
  held,v,_=snap();assert v[5]==1 and v[7]==1,('Capture did not retain Pending',v)
  committed=held[sh('ObjectCommitted'):sh('ObjectCommitted')+768]
  submit(0x6025,[ticket+1,epoch,canonical,1])
  rejected,v,_=snap();assert v[5]==1 and v[2]==ticket and v[4]==0,('Bind entered during capture',v)
  assert rejected[sh('ObjectCommitted'):sh('ObjectCommitted')+768]==committed
  # A rejected odd command remains visible until its owner withdraws it.
  # Restore the bound final descriptor before resuming its render; do not let
  # the deliberately invalid request become a later valid reservation.
  submit(canonical,words)
  edit_ram(lambda memory:struct.pack_into('>I',memory,0x3f6e0,1))
 for _ in range(30):
  c.run(1);ram,v,front=snap()
  if v[10]==1:break
 else:raise AssertionError(('No READY',v))
 assert v[8]==ticket and v[9]==epoch and v[5]==0,('binding ownership',v)
 # READY must describe the owned packed image, not a stale prior Command
 # pointer. This catches the captured-path R2 ABI bug independently of FS.
 decoded=struct.unpack_from('>8H',ram,sh('Command'))
 layout=(words[1]>>13)&7
 expected_layer=0x400 if layout in (0,1,2,3,4,6,7) else 0
 assert decoded[0]&0x400==expected_layer,('decoded layer enable',decoded,words)
 assert decoded[6]==words[6]&0x3fff,('decoded camera X',decoded,words)
 assert decoded[7]==words[7]&0xfff,('decoded camera Y',decoded,words)
 expected_bank=(struct.unpack_from('<H',t.state_chunks(c)[32],0x4a)[0]&1)^1
 assert v[23]==expected_bank,('READY bank differs from physical target',v[23],expected_bank)
 assert state.sample()[0]==before,'READY flipped without ARM'
 assert front==front0,'Back-frame drawing changed the visible CLUT'
 shadow=ram[sh('StageMaskSpace')+22016:sh('StageMaskSpace')+22528]
 assert shadow!=front,'Palette changes did not reach the frame-owned shadow'
 if name=='egg':
  report=json.loads((ROOT/'32x/generated/egg-render-source.json').read_text());native=struct.unpack('>256H',shadow);expected={}
  for source,slot in report['source_color_map'].items():
   if slot:
    color=report['source_palettes'][17][int(source)]&32767
    assert slot not in expected or expected[slot]==color,'Original Egg palette aliases disagree'
    expected[slot]=color
  assert len(expected)>20
  assert all((native[slot]&32767)==color for slot,color in expected.items()),'Egg shadow changed original RGB555'

 if native_hook:
  return native_hook(locals())
 submit(0x6027,[ticket,epoch+1,0xffff])
 c.run(2);assert snap()[1][10]==1 and state.sample()[0]==before,'Wrong epoch was accepted'
 # Wrong full ticket must not ARM even if its low-three-bit token matches.
 submit(0x6027,[ticket+8,epoch,0xffff])
 c.run(2);assert snap()[1][10]==1 and state.sample()[0]==before,'Wrong full ticket was accepted'
 submit(0x6027,[ticket,epoch,expected_bank^1])
 c.run(2);assert snap()[1][10]==1 and state.sample()[0]==before,'Wrong framebuffer bank was accepted'
 submit(0x6027,[ticket,epoch,expected_bank],0x6027)
 for _ in range(8):
  c.run(1);ram,v,front=snap()
  if v[7]==0:break
 assert v[12]==ticket and state.sample()[0]==before+1,('ARM did not present exactly once',v)
 assert front==shadow,'Physical flip did not commit its matching full CLUT'
 assert struct.unpack_from('<H',t.state_chunks(c)[32],0x4a)[0]&1==expected_bank,'Physical framebuffer latch differs from ARMed bank'
 submit(0x4001,struct.unpack('>4H',hud),0x4001)
 submit(0x6027,[ticket,epoch,0xffff],0x6027)
 c.run(2);assert state.sample()[0]==before+1,'Duplicate ARM flipped twice'
 # Fill the pending slot while the next active frame is waiting for ARM.
 submit(0x6025,[ticket+1,epoch,canonical,0],0x6025)
 submit(canonical,words)
 for _ in range(30):
  c.run(1)
  if snap()[1][10]==1:break
 assert snap()[1][8]==ticket+1 and snap()[1][10]==1
 submit(0x6025,[ticket+2,epoch,canonical,1],0x6025)
 submit(canonical,words);c.run(2)
 assert snap()[1][5]==1 and snap()[1][6]==ticket+2
 submit(0x6025,[ticket+3,epoch,canonical,0])
 assert snap()[1][5]==1 and snap()[1][6]==ticket+2,'Full pending slot was overwritten'
 submit(0x6029,[epoch+1],0x6029)
 ram,v,_=snap();assert v[0]==0 and v[1]==epoch+1 and v[5]==0 and v[7]==0
 assert struct.unpack_from('>I',ram,sh('BossPaletteTarget'))[0]==0x20004200,'Drain retained a shadow pointer'
 old_presented=state.sample()[0]
 submit(0x6027,[ticket,epoch,expected_bank])
 c.run(2);assert c.word(0xa402)!=0x6027 and state.sample()[0]==old_presented,'Drained epoch accepted stale ARM'
 result=dict(passed=True,capture_pending_blocks_next_bind=bool(os.environ.get('BOSS_CAPTURE_PENDING_HOLD')),encounter=name,rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),full_ticket=ticket,epoch=epoch,owned_packed_layer_and_camera_decoded=True,wrong_same_token_ticket_rejected=True,wrong_epoch_rejected=True,wrong_bank_rejected=True,physical_bank_matches=True,stale_arm_after_drain_rejected=True,configure_requires_drain=True,mid_binding_drain=True,full_queue_not_overwritten=True,duplicate_arm_no_extra_flip=True,ready_without_flip=True,shadow_before_arm=True,one_arm_one_flip=True,matching_clut_commit=True,source_RGB555_egg=name=='egg',drain_restores_physical_palette=True,scope='Actual transport and ownership correctness; stationary fixture, no NTSC claim.')
 (ROOT/f'32x/generated/test-boss-frame-pipeline-{name}.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)
if __name__=='__main__':main(sys.argv[1]);sys.stdout.flush();os._exit(0)


