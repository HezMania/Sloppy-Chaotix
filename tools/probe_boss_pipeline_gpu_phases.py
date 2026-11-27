"""Diagnostic full-ticket pipeline phase trace. Never a speed acceptance test.

Clones the existing SH2 ownership routines without changing their predicates.
The only additions are WDT phase stamps. State serialization is explicitly
diagnostic and may change idle scheduling; native slot observations are retained
alongside every GPU event rather than treated as a performance pass.
"""
import hashlib,json,os,re,struct,subprocess,sys
from pathlib import Path
import test_sound as em
from test_32x_sonic import address,physical_rom_offset,diagnostic_rom_address
from test_ring_loss import RenderState
from test_level_entry import request_stage
def sh2_rom_base():
    return physical_rom_offset(address('Mars_SH2Program'))


ROOT=Path(__file__).resolve().parents[1]

def assemble(stem,source):
    stem.with_suffix('.asm').write_text(source)
    p=subprocess.run([str(ROOT/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(stem.with_suffix('.asm').relative_to(ROOT))+','+str(stem.with_suffix('.bin').relative_to(ROOT))+',,'+str(stem.with_suffix('.lst').relative_to(ROOT))],cwd=ROOT,capture_output=True)
    assert not p.returncode,p.stdout+p.stderr
    return stem.with_suffix('.bin').read_bytes(),stem.with_suffix('.lst').read_text()

def instrument(image,listing):
    def label(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)
    source=(ROOT/'32x/boss-frame-pipeline.asm').read_text()
    blocks=[]
    def stamp(event):return f''' sts.l pr,@-r15
 mov.l r0,@-r15
 mov #{event},r0
 bsr DiagLog
 nop
 mov.l @r15+,r0
 lds.l @r15+,pr
'''
    ranges=[('BossPipeRead','BossPipeFinish'),('BossPipeFinish','BossPipeArmQueued'),('BossPipeArmQueued','BP_PaletteBegin'),('BossPipePaletteCommit','BossPaletteTarget')]
    for start,end in ranges:
        body=source[source.index(start+':'):source.index(end+':')]
        if start=='BossPipeRead':
            body=body.replace('        bsr BP_PaletteBegin\n        nop',f'        mov.l #${label("BP_PaletteBegin"):X},r0\n        jsr @r0\n        nop\n'+stamp(8))
        elif start=='BossPipeFinish':
            body=body.replace('        mov.l r0,@(BP_Ready,r1)\nBP_WaitArm:', '        mov.l r0,@(BP_Ready,r1)\n'+stamp(12)+'BP_WaitArm:')
            body+='\nBP_ReadLegacy: rts\n mov #0,r0\n lits\n'
        elif start=='BossPipeArmQueued':
            body=body.replace('        mov.l r0,@(BP_LastArmed,r2)','        mov.l r0,@(BP_LastArmed,r2)\n'+stamp(16))
        else:body=body.replace('        bt BP_PaletteDone','        bt BP_PaletteDone\n'+stamp(20),1)
        # Every routine's local namespace is independent in its clone.
        local=re.findall(r'^([A-Za-z_]\w*):',body,re.M)
        for n in sorted(set(local),key=len,reverse=True):body=re.sub(r'\b'+n+r'\b','D_'+start+'_'+n,body)
        blocks.append(body)
    equates=source[:source.index('BossPipeSlave:')]
    for n in ('BossPipeState','PackedFrame','HudFrame','StageFrame','CaptureObjects','CollectWallMasks','StageMaskSpace'):
        equates+=f'\n{n}: equ ${label(n):X}\n'
    log='''DiagLog:
 mov.l r1,@-r15
 mov.l r2,@-r15
 mov.l r3,@-r15
 mov.l r4,@-r15
 mov.l r5,@-r15
 mov r0,r5
 mov.l #$2603F200,r1
 mov.l #$20000000+BossPipeState,r2
 mov.l @(BP_ActiveTicket,r2),r3
 mov r3,r0
 and #15,r0
 shll2 r0
 shll2 r0
 shll r0
 add r0,r1
 mov r5,r0
 cmp/eq #8,r0
 bf DiagKeepPrevious
 mov #-1,r0
 mov.l r0,@(12,r1)
 mov.l r0,@(16,r1)
 mov.l r0,@(20,r1)
DiagKeepPrevious:
 mov.l r3,@r1
 mov.l @(BP_ActiveEpoch,r2),r0
 mov.l r0,@(4,r1)
 mov.l #$FFFFFE81,r2
 mov.b @r2,r0
 extu.b r0,r0
 add r5,r1
 mov.l r0,@r1
 mov.l @r15+,r5
 mov.l @r15+,r4
 mov.l @r15+,r3
 mov.l @r15+,r2
 mov.l @r15+,r1
 rts
 nop
 lits
'''
    # One timer setup, at each render start, using interval mode and masked IRQ.
    blocks[0]=blocks[0].replace(stamp(8),''' mov.l r0,@-r15
 mov.l r2,@-r15
 mov.l #$FFFFFE80,r2
 mov.w #$A527,r0
 mov.w r0,@r2
 mov.l @r15+,r2
 mov.l @r15+,r0
'''+stamp(8))
    stem=ROOT/f'TEMPfolder/pipeline-gpu-phases-{os.getpid()}'
    code,text=assemble(stem,' org $0603F400\n'+equates+'\n'.join(blocks)+log)
    assert len(code)<0x700,len(code)
    image=bytearray(image)
    image[sh2_rom_base()+0x3f200:sh2_rom_base()+0x3f400]=b'\xff'*512
    image[sh2_rom_base()+0x3f400:sh2_rom_base()+0x3f400+len(code)]=code
    for start,_ in ranges:
        target=int(re.search(r'^([0-9A-F]+)[^\n]*\bD_'+start+'_'+start+':',text,re.M)[1],16)
        jump,_=assemble(stem.with_name(stem.name+'-'+start),f' org ${label(start):X}\n mov.l #${target:X},r0\n jmp @r0\n nop\n lits\n')
        assert len(jump)<=16
        off=sh2_rom_base()+label(start)-0x06000000;image[off:off+len(jump)]=jump
    struct.pack_into('>I',image,0x3dc,(0x3f400+len(code)+3)&~3)
    struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
    return bytes(image)

def native_instrument(image):
    assert not 0x880000<=address('Mars_VBlank')<0x900000, 'Legacy serialized native stamper uses retired ARM-call patterns; use probe_boss_gpu_post_run for mapped RV0 diagnostics'
    image=bytearray(image);base=0x95000;assert image[base:base+2048]==b'\xff'*2048
    def stamp(off):return f''' move.w sr,-(sp)
 move.w d0,-(sp)
 move.w ($FFFFFE0E).w,d0
 move.w d0,${off:X}(a0)
 move.w ($C00008).l,d0
 move.w d0,${off+2:X}(a0)
 move.w (sp)+,d0
 move.w (sp)+,ccr
'''
    def find(begin,end,needle):
        found=[i for i in range(address(begin),address(end),2) if image[i:i+len(needle)]==needle]
        assert len(found)==1,(begin,found);return found[0]
    ready=find('BPN_EndNative','BPN_CapturePacket',bytes.fromhex('006800080000'))
    assert image[ready+6:ready+8]==bytes.fromhex('42b9')
    md=find('BPN_EndCapture','BPN_Command',bytes.fromhex('0068001000004e75'))
    commit=find('BPN_CommitPhysical','BPN_DescriptorWaiting',struct.pack('>HI',0x4eb9,address('BP_MD_Replay')))
    arm=address('BPN_ArmSlot');end=address('BPN_CommitPhysical');calls=[]
    for i in range(arm,end,2):
        if image[i:i+2]==b'\x61\x00' and i+2+struct.unpack_from('>h',image,i+2)[0]==address('BPN_Command'):calls.append(i)
    assert len(calls)==1,calls
    arm=calls[0];assert image[arm+4:arm+6]==bytes.fromhex('4a79')
    late_needle=struct.pack('>HI',0x4ef9,address('BPN_LatePump'))
    late_sites=[i for i in range(0,0x10000,2) if image[i:i+6]==late_needle]
    assert len(late_sites)==1,late_sites
    late=late_sites[0]
    def late_stamp(base):
        return f''' move.w sr,-(sp)
 move.w d0,-(sp)
 move.w ($FFFFFE0E).w,d0
 move.w d0,(${base:X}).l
 move.w ($C00008).l,d0
 move.w d0,(${base+2:X}).l
'''+''.join(f' move.w (${src:X}).l,d0\n move.w d0,(${base+4+i*2:X}).l\n' for i,src in enumerate((0xffff3c00,0xffff3c02,0xffff3c04,0xffff4e00,0xffff4e02,0xffff4e04)))+''' move.w (sp)+,d0
 move.w (sp)+,ccr
'''
    def raw(b):return ' dc.b '+','.join('$%02X'%x for x in b)+'\n'
    source=f''' org ${base:X}
ReadyStamp:
 move.l #$FFFFFFFF,$34(a0)
 move.l #$FFFFFFFF,$38(a0)
 move.l #$FFFFFFFF,$3C(a0)
{stamp(0x30)}{raw(image[ready:ready+12])} jmp (${ready+12:X}).l
MDStamp:
{stamp(0x3c)} ori.w #$10,(a0)
 rts
ArmStamp:
{stamp(0x34)} jsr (${address('BPN_Command'):X}).l
{raw(image[arm+4:arm+10])} jmp (${arm+10:X}).l
CommitStamp:
{stamp(0x38)} jmp (${address('BP_MD_Replay'):X}).l
LateStamp:
{late_stamp(0xffff7fc0)} jsr (${address('BPN_LatePump'):X}).l
{late_stamp(0xffff7fd0)} rts
'''
    stem=ROOT/f'TEMPfolder/pipeline-native-stamps-{os.getpid()}';stem.with_suffix('.asm').write_text(source)
    p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))+',,'+str(stem.with_suffix('.lst'))],capture_output=True)
    assert not p.returncode,p.stdout+p.stderr
    code=stem.with_suffix('.bin').read_bytes();assert len(code)<2048
    text=stem.with_suffix('.lst').read_text()
    hooks=[(ready,'ReadyStamp',False),(md,'MDStamp',False),(arm,'ArmStamp',False),(commit,'CommitStamp',True)]
    # The extra native wrapper is optional to keep event-only comparisons.
    if os.environ.get('BOSS_PHASE_LATE_WRAPPER')=='1':hooks.append((late,'LateStamp',False))
    for site,name,jsr in hooks:
        target=int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',text,re.M)[1],16)
        image[site:site+6]=struct.pack('>HI',0x4eb9 if jsr else 0x4ef9,target)
    image[base:base+len(code)]=code
    struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
    return bytes(image)

def main(encounter,frames):
    path=Path(os.environ['ENGINE_TEST_ROM']);original=path.read_bytes()
    em.test_rom=lambda:instrumented
    instrumented=native_instrument(instrument(original,Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()))
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
    c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
    c.word(0xff84,1);c.word(0xff00,0);c.byte(0xffcd,0)
    for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
    request_stage(c,(0x504,0x204,0x304,0x404,0x604,0x800,0x800)[encounter-1],encounter=encounter)
    settled=0
    for _ in range(1800):
        c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
        settled=settled+1 if c.byte(0xf600)==12 and c.byte(0xd005)==2 else 0
        if settled==120:break
    assert settled==120
    c.word(0x7bd0,1)
    if encounter==5:c.byte(0x7d7c,1)
    if encounter==3:c.byte(0x7d7a,1)
    c.word(0x7b80,2)
    state=RenderState(c);observations=[]
    for frame in range(frames):
        c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
        state.sample();raw=state.buffer.raw;at=12
        while at+5<len(raw):
            kind,size=struct.unpack_from('<BI',raw,at);at+=5
            if kind==36:break
            at+=size
        else:raise AssertionError('Missing SDRAM')
        data=raw[at:at+size];ram=bytearray(size);ram[::2]=data[1::2];ram[1::2]=data[::2]
        slots=[[c.word(base+off) for off in(0,2,4,6,8,0x30,0x32,0x34,0x36,0x38,0x3a,0x3c,0x3e)] for base in(0x3c00,0x4e00)]
        observations.append(dict(video=frame,native=c.word(0xfe0e),hv=c.word(0xfe04),slots=slots,late_entry=[c.word(0x7fc0+i*2) for i in range(8)],late_exit=[c.word(0x7fd0+i*2) for i in range(8)],mode=c.word(0x7b82),fault=c.word(0x7bac),gpu=[list(struct.unpack_from('>8I',ram,0x3f200+i*32)) for i in range(16)]))
    report=dict(diagnostic_only=True,serializes_each_video=True,late_wrapper=os.environ.get('BOSS_PHASE_LATE_WRAPPER')=='1',wdt_tick_ms=8192/23000000*1000,rom_sha256=hashlib.sha256(original).hexdigest(),encounter=encounter,events=['ticket','epoch','renderStartWDT','readyWDT','FSQueuedWDT','physicalFlipWDT','unused','unused'],native_slot_fields=['state','epoch','ticket','slotIndex','legacyCOMM8','NativeReadyFrame','NativeReadyHV','ARMRequestFrame','ARMRequestHV','PhysicalCommitFrame','PhysicalCommitHV','MDReadyFrame','MDReadyHV'],observations=observations)
    out=ROOT/f'TEMPfolder/boss-gpu-phases-{encounter}.json';out.write_text(json.dumps(report,indent=2));print(out)

if __name__=='__main__':main(int(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 180)
