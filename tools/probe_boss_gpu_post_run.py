"""Post-run GPU WDT trace: native reads during play, one serialization afterward.

Instrumentation adds SH2 logging overhead. This is diagnostic evidence only,
never a strict NTSC acceptance test. No native observer or per-video save exists.
"""
import ctypes as C
import hashlib,json,os,re,struct,sys
from pathlib import Path
import test_sound as em
from test_32x_sonic import address,physical_rom_offset,diagnostic_rom_address
from test_level_entry import request_stage
from probe_boss_pipeline_gpu_phases import instrument,assemble
def sh2_rom_base():
    return physical_rom_offset(address('Mars_SH2Program'))


ROOT=Path(__file__).resolve().parents[1]
LOG_START,LOG_END,CODE_START,STACK_FLOOR=0x3f200,0x3f400,0x3f400,0x3f700

def expanded_native_records(records,catalogue):
    """Observe the exact pre-bucket records of a sealed compound packet."""
    if catalogue is None:return records
    result=[];index=0;count=struct.unpack_from('>H',catalogue)[0]
    while index<len(records):
        sx,sy,tag=records[index]
        if tag&0xfc07==0xc003 and index+1<len(records) and records[index+1][2]&0xc4ff==0xc4ff:
            identity=(tag>>3)&127
            sx=sx or 256;sy=sy or 256;scaled=(sx,sy)!=(256,256)
            if identity==127:
                consumed=7*(2 if scaled else 1)
                assert index+consumed<=len(records)
                inline=b''.join(struct.pack('>3H',*r)for r in records[index+2:index+consumed])
                parts=[struct.unpack_from('>bbBB',inline,at)for at in range(0,28,4)]
                assert all(p[2]==0x17 and p[3]==(0x80 if i==6 else 0)for i,p in enumerate(parts)), 'Malformed inline compound observation'
            else:
                assert identity<count,('Compound observation ID',identity,count)
                start,end=struct.unpack_from('>2H',catalogue,2+identity*2)
                assert end>=start and (end-start)%4==0
                consumed=(end-start)//4*(2 if scaled else 1)
                parts=[struct.unpack_from('>bbBB',catalogue,at)for at in range(start,end,4)]
                assert all(not r[2] for r in records[index+2:index+consumed]),'Nonempty compound placeholders'
            assert consumed>=2 and index+consumed<=len(records)
            x,y,node=records[index+1];base=node&0xff80
            for dy,dx,model,flip in parts:
                if scaled:result.append((sx,sy,0xc001))
                if base&0x100:dx=-dx
                if base&0x200:dy=-dy
                result.append(((x+dx)&65535,(y+dy)&65535,(base^((flip&3)<<8))|model))
            index+=consumed
        else:
            if tag:result.append(records[index])
            index+=1
    assert len(result)<=128
    return result

def add_object_stage(image,listing,stage):
    """Time the original private call, including its actual owner/ACK waits.

    The shared dispatcher is cloned verbatim except this call and absolute
    tail jumps. Both tail targets overwrite R0 immediately. No drawable,
    sampling loop, cache operation, synchronization or frame predicate changes.
    """
    assert stage in ('all','tag','hist','decodehist','decode','row0','body','word0','sprite','polygon','ring','particle','pool','wordhits','purgehits','codecmisses')
    def label(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)
    stem=ROOT/f'TEMPfolder/pipeline-gpu-phases-{os.getpid()}'
    source=stem.with_suffix('.asm').read_text()
    # Stage attribution needs render/READY only. Keep queued-FS/flip routines
    # original and reclaim their unused clone bytes, retaining the stack guard.
    source=source[:source.index('D_BossPipeArmQueued_BossPipeArmQueued:')]+source[source.index('DiagLog:'):]
    if stage in ('hist','decodehist','pool','wordhits','purgehits','codecmisses'):source=source[:source.index('DiagLog:')]+'DiagLog:\n rts\n nop\n lits\n'
    source=source.replace(' mov.l r0,@(20,r1)\nDiagKeepPrevious:',
        ' mov.l r0,@(20,r1)\n mov #0,r0\n mov.l r0,@(24,r1)\n mov.l r0,@(28,r1)\nDiagKeepPrevious:')
    body=(ROOT/'32x/objects-sh2.asm').read_text().split('ObjectCTTZSpecialRecord:',1)[1].split('ObjectRecordRect:',1)[0]
    body=body.replace('        jsr @r7\n        nop','        bsr StageCall\n        nop')
    body=body.replace('        bra ObjectResolvedModel\n        nop',f'        mov.l #${label("ObjectResolvedModel"):X},r0\n        jmp @r0\n        nop')
    body=body.replace('        bra ObjectAdvance\n        nop',f'        mov.l #${label("ObjectAdvance"):X},r0\n        jmp @r0\n        nop')
    body=body.replace('ObjectCTTZSpecialDone','StageObjectDone')
    tests={'all':'','tag':'','decodehist':'','decode':'','row0':'','pool':'','wordhits':'','purgehits':'','codecmisses':'','hist':' tst #128,r0\n bt StageSkip\n','body':' mov.w #179,r1\n cmp/eq r1,r0\n bf StageSkip\n',
           'word0':' mov.w #128,r1\n cmp/eq r1,r0\n bf StageSkip\n',
           'sprite':' tst #128,r0\n bt StageSkip\n',
           'polygon':' mov #38,r1\n cmp/hs r1,r0\n bf StageSkip\n mov #42,r1\n cmp/hi r1,r0\n bt StageSkip\n',
           'ring':' cmp/eq #32,r0\n bf StageSkip\n',
           'particle':' cmp/eq #36,r0\n bt StageSelected\n cmp/eq #37,r0\n bf StageSkip\nStageSelected:\n'}
    equates=''.join(f'\n{n}: equ ${label(n):X}\n'for n in ('BGTexture','ObjectFrameOrigin','ObjectRectCountPointer'))
    helper='''StageCall:
 sts.l pr,@-r15
 mov.l r0,@-r15
 mov.l r1,@-r15
 mov.l r2,@-r15
 mov.l #$FFFFFE80,r1
 mov.w #$A527,r0
 mov.w r0,@r1
 add #1,r1
 mov.b @r1,r0
 extu.b r0,r0
 mov.l r0,@-r15
 mov.l @(4,r15),r2
 mov.l @(8,r15),r1
 mov.l @(12,r15),r0
 jsr @r7
 nop
 mov.l r0,@-r15
 mov.l r1,@-r15
 mov.l r2,@-r15
 mov.l r3,@-r15
 mov.l r4,@-r15
 mov.l r5,@-r15
 mov.l @(36,r15),r0
 extu.b r0,r0
'''+tests[stage]+''' mov.l #$FFFFFE81,r1
 mov.b @r1,r2
 extu.b r2,r2
 mov.l @(24,r15),r0
 sub r0,r2
 mov r2,r0
 and #255,r0
 mov r0,r2
 mov.l #$20000000+BossPipeState,r1
 mov.l @(32,r1),r0
 and #15,r0
 shll2 r0
 shll2 r0
 shll r0
 mov.l #$2603F200,r1
 add r0,r1
 mov.l @(24,r1),r0
 add r2,r0
 mov.l r0,@(24,r1)
 mov.l @(28,r1),r0
 add #1,r0
 mov.l r0,@(28,r1)
StageSkip:
 mov.l @r15+,r5
 mov.l @r15+,r4
 mov.l @r15+,r3
 mov.l @r15+,r2
 mov.l @r15+,r1
 mov.l @r15+,r0
 add #16,r15
 lds.l @r15+,pr
 rts
 nop
 lits
'''
    if stage=='tag':
        helper=helper.replace(' extu.b r0,r0\n mov.l #$FFFFFE81',' extu.b r0,r0\n mov r0,r5\n mov.l #$FFFFFE81')
        helper=helper.replace(' add r2,r0\n mov.l r0,@(24,r1)',' mov r5,r0\n mov.l r0,@(24,r1)')
    if stage in ('hist','decodehist'):
        start=helper.index(' mov.l #$20000000+BossPipeState,r1')
        end=helper.index('StageSkip:')
        helper=helper[:start]+''' mov.l #$20000000+BossPipeState,r1
 mov.l @(32,r1),r3
 mov.w #128,r0
 cmp/hs r0,r3
 bf StageSkip
 mov.l @(36,r15),r0
 and #127,r0
 shll2 r0
 mov.l #$2603F200,r1
 add r0,r1
 mov.w @r1,r0
 extu.w r0,r0
 add r2,r0
 mov #-1,r4
 extu.w r4,r4
 cmp/hi r4,r0
 bf StageTicksFit
 mov r4,r0
StageTicksFit:
 mov.w r0,@r1
 mov.w @(2,r1),r0
 extu.w r0,r0
 add #1,r0
 cmp/hi r4,r0
 bf StageCallsFit
 mov r4,r0
StageCallsFit:
 mov.w r0,@(2,r1)
'''+helper[end:]
    if stage=='pool':
        bank=physical_rom_offset(address('CB_Bank_cttz'));workspace=struct.unpack_from('>I',image,bank+44)[0]
        start=helper.index(' mov.l #$FFFFFE81,r1',helper.index(' mov.l @(36,r15),r0'))
        end=helper.index('StageSkip:')
        helper=helper[:start]+f''' cmp/eq #36,r0
 bt PoolSelected
 cmp/eq #37,r0
 bf StageSkip
PoolSelected:
 mov.l #$20000000+BossPipeState,r1
 mov.l @(32,r1),r0
 mov.w #128,r3
 cmp/hs r3,r0
 bf StageSkip
 mov.l #${label('BGTexture')+workspace+16+0x20000000:X},r1
 mov.l @(8,r1),r2
 mov.l @(52,r1),r3
 mov.l #$2603F200,r1
 mov.l @r1,r0
 cmp/hs r2,r0
 bt PoolMaxKept
 mov.l r2,@r1
PoolMaxKept:
 mov.l @(4,r1),r0
 add #1,r0
 mov.l r0,@(4,r1)
 tst r3,r3
 bt StageSkip
 mov.l @(8,r1),r0
 add #1,r0
 mov.l r0,@(8,r1)
 tst r2,r2
 bf StageSkip
 mov.l @(12,r1),r0
 add #1,r0
 mov.l r0,@(12,r1)
'''+helper[end:]
    if stage in ('decode','decodehist'):helper=helper.replace(' jsr @r7\n nop',f' mov.l #${label("SSZDecodePose"):X},r0\n jsr @r0\n nop')
    if stage=='decodehist':
        bank=physical_rom_offset(address('CB_Bank_cttz'));header=struct.unpack_from('>16I',image,bank)
        helper=helper.replace('StageCall:\n','StageCall:\n mov r9,r0\n')
        lookup=f''' mov.l @(36,r15),r3
 mov.l #$1FFFFFFF,r0
 and r0,r3
 mov.l #${label('BGTexture'):X},r0
 sub r0,r3
 mov.l #${0x20000000+label('BGTexture')+header[1]:X},r4
 mov #0,r5
StageFindPrimitive:
 mov.l @r4,r0
 cmp/eq r3,r0
 bt StagePrimitiveFound
 add #16,r4
 add #1,r5
 mov r5,r0
 cmp/eq #{header[5]},r0
 bt StageSkip
 bra StageFindPrimitive
 nop
StagePrimitiveFound:
 mov r5,r0
'''
        helper=helper.replace(' mov.l @(36,r15),r0\n and #127,r0\n',lookup)
    row_patch=None
    if stage=='row0':
        native_bank=physical_rom_offset(address('CB_Bank_cttz'));header=struct.unpack_from('>16I',image,native_bank)
        kernel_listing=Path(os.environ.get('BOSS_GPU_SYMBOLS',str(Path(os.environ['ENGINE_TEST_ROM']).with_suffix(''))+'-symbols'))/'boss-cttz-kernel-0.lst'
        kl=kernel_listing.read_text()
        local=lambda n:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',kl,re.M)[1],16)
        row_patch=native_bank+header[8]+local('BossRowSharedDecode')
        prefix=bytes(image[row_patch:row_patch+16])
        assert prefix==bytes.fromhex('2fb62f162f262f362f462f662f762f86'),prefix.hex()
        bg=label('BGTexture');resume=bg+header[8]+local('BossRowSharedDecode')+16
        scratch=bg+header[8]+local('BossRowScratch');stream=bg+header[3]
        raw=' dc.b '+','.join('$%02X'%b for b in prefix)+'\n'
        post=helper[helper.index(' mov.l r0,@-r15',helper.index(' jsr @r7')):]
        post=post.replace(' mov.l @(36,r15),r0\n extu.b r0,r0\n','').replace(' add #16,r15',' add #4,r15')
        extra=f'''StageRowEntry:
 mov.l r1,@-r15
 mov.l #${stream:X},r0
 cmp/eq r1,r0
 mov.l @r15+,r1
 bf StageRowUntimed
 mov.l r1,@-r15
 mov.l #${scratch:X},r0
 cmp/eq r11,r0
 mov.l @r15+,r1
 bf StageRowUntimed
 add #-8,r15
 mov.l r0,@-r15
 mov.l r1,@-r15
 mov.l r2,@-r15
 mov.l #$FFFFFE80,r1
 mov.w #$A527,r0
 mov.w r0,@r1
 add #1,r1
 mov.b @r1,r0
 extu.b r0,r0
 mov.l r0,@(16,r15)
 mov.l @r15+,r2
 mov.l @r15+,r1
 mov.l @r15+,r0
 mov.l #StageRowReturn,r0
 mov.l r0,@r15
{raw} mov.l #${resume:X},r0
 jmp @r0
 nop
StageRowUntimed:
{raw} mov.l #${resume:X},r0
 jmp @r0
 nop
StageRowReturn:
'''+post
    else:extra=helper if stage in ('decode','decodehist') else '\nStageObject:'+body+helper
    if stage=='wordhits':
        native_bank=physical_rom_offset(address('CB_Bank_cttz'));header=struct.unpack_from('>16I',image,native_bank)
        symbol_dir=Path(os.environ.get('BOSS_GPU_SYMBOLS',str(Path(os.environ['ENGINE_TEST_ROM']).with_suffix(''))+'-symbols'))
        kernel_offsets=json.loads((symbol_dir/'boss-cttz-render-source.json').read_text())['kernel_offsets']
        local=[]
        for cpu in(0,1):
            kl=(symbol_dir/f'boss-cttz-kernel-{cpu}.lst').read_text()
            local.append(lambda n,kl=kl:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',kl,re.M)[1],16))
        shared=label('BGTexture')+header[8]+local[0]('BossDirectWordShared')
        extra=''
        for cpu in(0,1):
            p=f'Word{cpu}';base=0x2603f200+cpu*128
            extra+=f'''{p}:
 sts.l pr,@-r15
 mov.l r1,@-r15
 mov.l r2,@-r15
 mov.l r3,@-r15
 mov.l r4,@-r15
 mov.l r5,@-r15
 mov.l #${shared:X},r0
 jsr @r0
 nop
 mov.l r0,@-r15
 mov.l #$20000000+BossPipeState,r1
 mov.l @(32,r1),r1
 mov.w #128,r2
 cmp/hs r2,r1
 bf {p}Done
 mov r0,r2
 mov.l @(60,r14),r0
 and #1,r0
 shll r0
 add r2,r0
 shll2 r0
 mov.l #${base:X},r3
 add r0,r3
 mov.l @r3,r0
 add #1,r0
 mov.l r0,@r3
 tst r2,r2
 bf {p}Done
 mov.w #256,r0
 cmp/eq r0,r4
 bt {p}XOK
 mov.l #${base+16:X},r3
 bsr {p}Inc
 nop
{p}XOK:
 mov.l @(36,r14),r2
 mov.w #256,r0
 cmp/eq r0,r2
 bt {p}YOK
 mov.l #${base+20:X},r3
 bsr {p}Inc
 nop
{p}YOK:
 mov.l @(16,r14),r0
 cmp/eq r9,r0
 bt {p}LeftOK
 mov.l #${base+24:X},r3
 bsr {p}Inc
 nop
{p}LeftOK:
 cmp/eq r10,r12
 bt {p}Done
 mov.l #${base+28:X},r3
 bsr {p}Inc
 nop
{p}Done:
 mov.l @r15+,r0
 mov.l @r15+,r5
 mov.l @r15+,r4
 mov.l @r15+,r3
 mov.l @r15+,r2
 mov.l @r15+,r1
 lds.l @r15+,pr
 rts
 nop
{p}Inc:
 mov.l @r3,r0
 add #1,r0
 mov.l r0,@r3
 rts
 nop
 lits
'''
    if stage=='purgehits':
        native_bank=physical_rom_offset(address('CB_Bank_cttz'));header=struct.unpack_from('>16I',image,native_bank)
        symbol_dir=Path(os.environ.get('BOSS_GPU_SYMBOLS',str(Path(os.environ['ENGINE_TEST_ROM']).with_suffix(''))+'-symbols'))
        kernel_offsets=json.loads((symbol_dir/'boss-cttz-render-source.json').read_text())['kernel_offsets']
        kl=[(symbol_dir/f'boss-cttz-kernel-{i}.lst').read_text()for i in(0,1)]
        def local(cpu,name):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',kl[cpu],re.M)[1],16)
        real=label('BGTexture')+kernel_offsets[1]+local(1,'BossParallelDraw')
        extra=f'''PurgeSourceClass:
 mov.l r0,@-r15
 mov.l r1,@-r15
 mov.l r2,@-r15
 mov.l r3,@-r15
 mov.l r4,@-r15
 mov.l r5,@-r15
 mov.l #$20000000+BossPipeState,r0
 mov.l @(32,r0),r0
 mov.w #128,r3
 cmp/hs r3,r0
 bf PurgeClassDone
 mov #0,r5
 mov.l @(20,r1),r0
 cmp/pz r0
 bt PurgeClassCount
 mov.l @(48,r1),r4
 mov.l #$1FFFFFFF,r0
 and r0,r4
 and r0,r2
 cmp/hs r2,r4
 bf PurgeClassLow
 mov.l @(32,r2),r3
 add r2,r3
 mov #1,r5
 cmp/hs r3,r4
 bf PurgeClassCount
 mov.l @(28,r2),r3
 add r2,r3
 mov #4,r5
 cmp/hs r3,r4
 bf PurgeClassCount
 mov.w #72768/4,r3
 shll2 r3
 add r2,r3
 mov #3,r5
 cmp/hs r3,r4
 bf PurgeClassCount
 bra PurgeClassOther
 nop
PurgeClassLow:
 mov.l #${label('SSZCacheFirstBase')+0x20000000:X},r0
 mov.l @r0,r2
 cmp/hs r2,r4
 bf PurgeClassOther
 mov.l #${label('SSZCacheFirstBytes')+0x20000000:X},r0
 mov.l @r0,r3
 add r2,r3
 mov #2,r5
 cmp/hs r3,r4
 bf PurgeClassCount
PurgeClassOther:
 mov #5,r5
PurgeClassCount:
 shll2 r5
 mov.l #$2603F200,r3
 add r5,r3
 mov.l @r3,r0
 add #1,r0
 mov.l r0,@r3
PurgeClassDone:
 mov.l @r15+,r5
 mov.l @r15+,r4
 mov.l @r15+,r3
 mov.l @r15+,r2
 mov.l @r15+,r1
 mov.l @r15+,r0
 mov.l #${real:X},r7
 jmp @r7
 nop
 lits
'''
    if stage=='codecmisses':
        decode_source=Path(os.environ.get('BOSS_GPU_DECODE_SOURCE',ROOT/'32x/ssz-renderer.asm'))
        decoder=decode_source.read_text().split('SSZDecodeInto:',1)[1].split('SSZCacheFound:',1)[0]
        decoder='SSZDecodeInto:'+decoder
        direct=re.search(r'^([0-9A-F]+)[^\n]*\bSSZDirectPalette16:',listing,re.M)
        assert direct is None or 'SSZDirectPalette16'in decoder, 'Set BOSS_GPU_DECODE_SOURCE to the immutable matching decoder source'
        if direct is None and 'SSZPalette16Existing:'in decoder:
            a=decoder.index('SSZPalette16:');b=decoder.index('SSZPalette16Existing:')+len('SSZPalette16Existing:')
            decoder=decoder[:a]+'SSZPalette16:'+decoder[b:]
        if direct:decoder=decoder.replace('SSZDirectPalette16','Miss_DirectExternal')
        names=re.findall(r'^([A-Za-z_]\w*):',decoder,re.M)
        for name in sorted(set(names),key=len,reverse=True):decoder=re.sub(r'\b'+name+r'\b','Miss_'+name,decoder)
        saves=''.join(f' mov.l r{i},@-r15\n'for i in range(6))
        restores=''.join(f' mov.l @r15+,r{i}\n'for i in reversed(range(6)))
        decoder=decoder.replace('Miss_SSZSourceAddressReady:\n','Miss_SSZSourceAddressReady:\n sts.l pr,@-r15\n'+saves+' bsr MissLog\n nop\n'+restores+' lds.l @r15+,pr\n')
        if direct:decoder+=f'\nMiss_DirectExternal:\n mov.l #${direct[1]},r5\n jmp @r5\n nop\n'
        extra=decoder+('\nSSZDirectPalette16: equ $'+direct[1]+'\n'if direct else'')+f'''
CommonLZDecode: equ ${label('CommonLZDecode'):X}
WaterSelectRing: equ ${label('WaterSelectRing'):X}
ObjectArtBank: equ ${label('ObjectArtBank'):X}
MissLog:
 mov.l #$20000000+BossPipeState,r0
 mov.l @(32,r0),r0
 mov.w #128,r3
 cmp/hs r3,r0
 bf MissLogDone
 mov.l #${label('ObjectArtBank')+0x20000000:X},r0
 mov.l @r0,r0
 cmp/eq #13,r0
 bf MissLogDone
 mov r7,r4
 mov.l #$1FFFFFFF,r0
 and r0,r4
 mov.l #BGTexture,r1
 sub r1,r4
 mov.l @(4,r1),r0
 mov.l @(20,r1),r5
 add r0,r1
 mov #0,r3
MissFind:
 mov.l @r1,r0
 cmp/eq r4,r0
 bt MissRecord
 add #16,r1
 add #1,r3
 dt r5
 bf MissFind
 mov #127,r3
MissRecord:
 shll2 r3
 mov.l #$2603F200,r1
 add r3,r1
 mov.l @r1,r0
 add #1,r0
 mov.l r0,@r1
MissLogDone:
 rts
 nop
 lits
'''
    extra=extra.replace(' mov.l #$FFFFFE80,r1\n mov.w #$A527,r0\n mov.w r0,@r1\n',
        ' mov.l #$FFFFFE80,r1\n mov.b @r1,r0\n tst #32,r0\n bf StageTimerEnabled\n mov.w #$A527,r0\n mov.w r0,@r1\nStageTimerEnabled:\n')
    code,clone_listing=assemble(stem.with_name(stem.name+'-stage'),source+equates+extra)
    end=CODE_START+len(code)
    assert end<STACK_FLOOR,('Stage instrumentation reaches stack floor',hex(end))
    image=bytearray(image);image[sh2_rom_base()+CODE_START:sh2_rom_base()+end]=code
    if stage in ('hist','decodehist','pool','wordhits','purgehits','codecmisses'):image[sh2_rom_base()+LOG_START:sh2_rom_base()+LOG_END]=bytes(LOG_END-LOG_START)
    if stage=='codecmisses':
        target=int(re.search(r'^([0-9A-F]+)[^\n]*\bMiss_SSZDecodeInto:',clone_listing,re.M)[1],16)
        jump,_=assemble(stem.with_name(stem.name+'-miss-jump'),f' org ${label("SSZDecodeInto"):X}\n mov.l #${target:X},r0\n jmp @r0\n nop\n lits\n')
        assert len(jump)<=16
        at=sh2_rom_base()+label('SSZDecodeInto')-0x06000000;image[at:at+len(jump)]=jump
        struct.pack_into('>I',image,0x3dc,(end+3)&~3)
        return bytes(image)
    if stage=='purgehits':
        target=int(re.search(r'^([0-9A-F]+)[^\n]*\bPurgeSourceClass:',clone_listing,re.M)[1],16)
        offset=kernel_offsets[0]+local(0,'BossParallelMasterOffset')
        assert struct.unpack_from('>I',image,native_bank+offset)[0]==real-label('BGTexture')
        struct.pack_into('>I',image,native_bank+offset,target-label('BGTexture'))
        struct.pack_into('>I',image,0x3dc,(end+3)&~3)
        return bytes(image)
    if stage=='wordhits':
        for cpu in(0,1):
            target=int(re.search(r'^([0-9A-F]+)[^\n]*\bWord'+str(cpu)+':',clone_listing,re.M)[1],16)
            offset=kernel_offsets[cpu]+local[cpu]('BossDirectWordAddress')
            assert struct.unpack_from('>I',image,native_bank+offset)[0]==shared
            struct.pack_into('>I',image,native_bank+offset,target)
        struct.pack_into('>I',image,0x3dc,(end+3)&~3)
        return bytes(image)
    if stage=='row0':
        target=int(re.search(r'^([0-9A-F]+)[^\n]*\bStageRowEntry:',clone_listing,re.M)[1],16)
        jump,_=assemble(stem.with_name(stem.name+'-row-jump'),f' org ${bg+header[8]+local("BossRowSharedDecode"):X}\n mov.l #${target:X},r0\n jmp @r0\n nop\n lits\n')
        assert len(jump)<=16
        image[row_patch:row_patch+len(jump)]=jump
        struct.pack_into('>I',image,0x3dc,(end+3)&~3)
        return bytes(image)
    if stage in ('decode','decodehist'):
        target=int(re.search(r'^([0-9A-F]+)[^\n]*\bStageCall:',clone_listing,re.M)[1],16)
        bank=physical_rom_offset(address('CB_Bank_cttz'));header=struct.unpack_from('>16I',image,bank)
        needle=struct.pack('>I',label('SSZDecodePose'))
        offsets=[i for i in range(header[8],header[7],4)if image[bank+i:bank+i+4]==needle]
        assert len(offsets)==2,('Unexpected CTTZ decoder literal count',offsets)
        for offset in offsets:struct.pack_into('>I',image,bank+offset,target)
        struct.pack_into('>I',image,0x3dc,(end+3)&~3)
        return bytes(image)
    target=int(re.search(r'^([0-9A-F]+)[^\n]*\bStageObject:',clone_listing,re.M)[1],16)
    jump,_=assemble(stem.with_name(stem.name+'-stage-jump'),f' org ${label("ObjectCTTZSpecialRecord"):X}\n mov.l #${target:X},r0\n jmp @r0\n nop\n lits\n')
    assert len(jump)<=16
    at=sh2_rom_base()+label('ObjectCTTZSpecialRecord')-0x06000000;image[at:at+len(jump)]=jump
    struct.pack_into('>I',image,0x3dc,(end+3)&~3)
    return bytes(image)

def patch(original,listing):
    assert len(original)==0x400000
    old_length=struct.unpack_from('>I',original,0x3dc)[0]
    assert old_length<=LOG_START,('Shared payload overlaps logger',hex(old_length))
    image=bytearray(instrument(original,listing))
    if os.environ.get('BOSS_GPU_STAGE'):
        image=bytearray(add_object_stage(image,listing,os.environ['BOSS_GPU_STAGE']))
        for name in ('BossPipeArmQueued','BossPipePaletteCommit'):
            at=sh2_rom_base()+int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',listing,re.M)[1],16)-0x06000000
            image[at:at+16]=original[at:at+16]
    end=struct.unpack_from('>I',image,0x3dc)[0]
    assert CODE_START<end<STACK_FLOOR,('SH2 clone reaches Slave stack floor',hex(end))
    assert LOG_END==CODE_START and LOG_END-LOG_START==16*32
    # The ordinary MM packer owns DF200 onward. Never extend the shared boot
    # load over that live ROM. A one-time SH2 bootstrap uses audited free ROM.
    payload=bytes(image[sh2_rom_base()+LOG_START:sh2_rom_base()+end])
    assert len(payload)%4==0
    if 0x880000<=address('Mars_VBlank')<0x900000:
        # This diagnostic runs separately from native/IRQ profilers. Its
        # transition-only bootstrap data owns the allocator's whole FF reserve.
        cpu=diagnostic_rom_address(size=4096)
        source_ranges=[(physical_rom_offset(cpu),physical_rom_offset(cpu)+4096)]
    else:
        # Compact-compound native code may own95200..95400. Only these audited
        # diagnostic subranges are candidates; never overwrite a live helper.
        source_ranges=[(0x95000,0x95800),(0x95400,0x95800)]
        # Newer builds own the start of the audited DAC-tail hole with the ring
        # solver. Only its exported end through the next song boundary is free.
        try:
            ring_floor_end=address('CB_RingFloorROMEnd')
        except AssertionError:
            ring_floor_end=None
        if ring_floor_end is not None:
            assert 0x95800<=ring_floor_end<=0x96000
            native_tail_end=ring_floor_end
            for helper_end in ('BPN_RingAppendROMEnd','CB_SqrtROMEnd','CB_SSZCompoundROMEnd'):
                try:
                    native_tail_end=max(native_tail_end,address(helper_end))
                except AssertionError:
                    pass
            assert ring_floor_end<=native_tail_end<=0x96000
            source_ranges.append(((native_tail_end+3)&~3,0x96000))
    source_base=next((base for base,limit in source_ranges
        if base+len(payload)<=limit and
        original[base:base+len(payload)]==b'\xff'*len(payload)),None)
    assert source_base is not None,'No audited diagnostic bootstrap source gap fits the payload'
    restore_end=STACK_FLOOR if os.environ.get('BOSS_GPU_STAGE')in('purgehits','codecmisses')else end
    # The short source-class clone can be smaller than instrument()'s initial
    # full clone. Remove its unused temporary tail too; those ROM bytes belong
    # to MM and are never part of the bootstrap payload.
    image[sh2_rom_base()+LOG_START:sh2_rom_base()+restore_end]=original[sh2_rom_base()+LOG_START:sh2_rom_base()+restore_end]
    image[source_base:source_base+len(payload)]=payload
    def label(name):
        return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',listing,re.M)[1],16)
    site=sh2_rom_base()+label('BossPipeRead')-0x06000000
    # The instrumenter's absolute jump literal identifies its cloned entry.
    clone_listing=(ROOT/f'TEMPfolder/pipeline-gpu-phases-{os.getpid()}.lst').read_text()
    entry=int(re.search(r'^([0-9A-F]+)[^\n]*\bD_BossPipeRead_BossPipeRead:',clone_listing,re.M)[1],16)
    bootstrap_start=(old_length+3)&~3
    stem=ROOT/f'TEMPfolder/gpu-post-run-bootstrap-{os.getpid()}'
    code,_=assemble(stem,f''' org ${0x06000000+bootstrap_start:X}
PostRunBootstrap:
 mov.l r1,@-r15
 mov.l r2,@-r15
 mov.l r3,@-r15
 mov.l #$20000000+PostRunInstalled,r1
 mov.l @r1,r0
 tst r0,r0
 bf PostRunInstalledReady
 mov.l #$02000000+${source_base:X},r1
 mov.l #$26000000+${LOG_START:X},r2
 mov.w #{len(payload)//4},r3
PostRunCopy:
 mov.l @r1+,r0
 mov.l r0,@r2
 add #4,r2
 dt r3
 bf PostRunCopy
 mov.l #$20000000+PostRunInstalled,r1
 mov #1,r0
 mov.l r0,@r1
PostRunInstalledReady:
 mov.l @r15+,r3
 mov.l @r15+,r2
 mov.l @r15+,r1
 mov.l #${entry:X},r0
 jmp @r0
 nop
 lits
 align 4
PostRunInstalled: dc.l 0
''')
    bootstrap_end=bootstrap_start+len(code)
    assert bootstrap_end<=LOG_START,('Bootstrap exceeds unused shared tail',hex(bootstrap_end))
    assert original[sh2_rom_base()+bootstrap_start:sh2_rom_base()+bootstrap_end]==b'\xff'*len(code)
    image[sh2_rom_base()+bootstrap_start:sh2_rom_base()+bootstrap_end]=code
    jump,_=assemble(stem.with_name(stem.name+'-jump'),f' org ${label("BossPipeRead"):X}\n mov.l #${0x06000000+bootstrap_start:X},r0\n jmp @r0\n nop\n lits\n')
    assert len(jump)<=16
    image[site:site+len(jump)]=jump
    struct.pack_into('>I',image,0x3dc,bootstrap_end)
    struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
    assert image[sh2_rom_base()+LOG_START:sh2_rom_base()+STACK_FLOOR]==original[sh2_rom_base()+LOG_START:sh2_rom_base()+STACK_FLOOR],'Live MM ROM was modified'
    return bytes(image),dict(original_shared_bytes=old_length,logger_start=LOG_START,logger_end=LOG_END,
        code_start=CODE_START,code_end=end,code_bytes=end-CODE_START,stack_floor=STACK_FLOOR,
        bootstrap_start=bootstrap_start,bootstrap_end=bootstrap_end,bootstrap_source_rom=source_base,
        bootstrap_bytes=len(payload),live_mm_rom_unchanged=True)

def sdram_once(core):
    core.dll.retro_serialize_size.restype=C.c_size_t
    size=core.dll.retro_serialize_size();buffer=C.create_string_buffer(size)
    assert core.dll.retro_serialize(buffer,size)
    raw=buffer.raw;at=12
    while at+5<len(raw):
        kind,length=struct.unpack_from('<BI',raw,at);at+=5
        if kind==36:
            data=raw[at:at+length];ram=bytearray(length)
            ram[::2]=data[1::2];ram[1::2]=data[::2]
            return ram
        at+=length
    raise AssertionError('Missing SDRAM')

def main(encounter,frames=1800,busy=False):
    path=Path(os.environ['ENGINE_TEST_ROM']);original=path.read_bytes()
    listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
    image,allocation=patch(original,listing)
    em.test_rom=lambda:image
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
    c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
    c.word(0xff84,1);c.word(0xff00,0);c.byte(0xffcd,0)
    for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
    c.word(0xf5ac,2)
    request_stage(c,(0x504,0x204,0x304,0x404,0x604,0x800,0x800)[encounter-1],encounter=encounter)
    def long(a):return c.word(a)<<16|c.word(a+2)
    settled=0
    for _ in range(2400):
        c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
        if c.word(0xf5aa)==0x4250:assert not c.word(0x7bac),('Cold pipeline fault',c.word(0x7bac))
        settled=settled+1 if c.byte(0xf600)==12 and c.byte(0xd005)==2 else 0
        if settled==120:break
    assert settled==120,'Encounter did not settle'
    c.word(0x7bda,1)
    if os.environ.get('BOSS_GPU_MAIN_CAPTURE'):
        c.byte(0x7d79,1)
    for _ in range(1200):
        c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
        assert not c.word(0x7bac),('Pipeline fault',c.word(0x7bac))
        if c.word(0x7b82)==2 and c.word(0x7bae) and long(0x7bb4)>=120:break
    else:raise AssertionError('Cold pipeline did not prime')
    frame_sets={};asset=None;compound_catalogue=None
    if encounter==5:
        symbol_dir=Path(os.environ.get('BOSS_GPU_SYMBOLS',str(path.with_suffix(''))+'-symbols'))
        asset=json.loads((symbol_dir/'boss-cttz-render-source.json').read_text())
        bank=physical_rom_offset(address('CB_Bank_cttz'))
        primitive_flags=[struct.unpack_from('>H',original,bank+asset['primitive_base']+i*16+14)[0]for i in range(len(asset['primitives']))]
        if 'compound_catalog_offset' in asset:
            at=bank+asset['compound_catalog_offset']
            compound_catalogue=original[at:at+asset['compound_catalog_bytes']]
    def observe(video):
        if asset:
            for slot in (0x3c00,0x4e00):
                state=c.word(slot)
                if not state&2 or state&0x8000:continue
                key=(c.word(slot+2),c.word(slot+4))
                if key in frame_sets:continue
                count=c.word(slot+0x20);assert count<=128
                records=[tuple(c.word(slot+0x64+i*6+j*2)for j in range(3))for i in range(count)]
                records=expanded_native_records(records,compound_catalogue)
                tags=[record[2]for record in records]
                ids=sorted(set(tag&127 for tag in tags if tag&0xc400==0xc400 and tag&128))
                assert all(i<len(asset['models'])for i in ids),ids
                primitives=sorted(set(part[2]for i in ids for part in asset['models'][i][4]))
                lz=[p for p in primitives if primitive_flags[p]not in(3,4,5)]
                size=sum(asset['primitives'][p][1]*asset['primitives'][p][2]for p in lz)
                visible=set();camx=c.word(slot+0x4c)&0x3fff;camy=c.word(slot+0x4e)&0xfff
                signed=lambda v:(v+32768)%65536-32768
                trunc=lambda a,b:(abs(a)//b)*(-1 if a<0 else 1)
                for i,(x,y,tag)in enumerate(records):
                    if not(tag&0xc400==0xc400 and tag&128):continue
                    model=tag&127;dx,dy,w,h=asset['models'][model][:4]
                    sx,sy=(records[i-1][:2]if i and records[i-1][2]==0xc001 else(256,256))
                    sx=sx or 256;sy=sy or 256
                    if tag&0x100:dx=-dx-w
                    if tag&0x200:dy=-dy-h
                    left=signed(x)-camx+trunc(dx*256,sx);top=signed(y)-camy+trunc(dy*256,sy)
                    width=(w*256+sx-1)//sx;height=(h*256+sy-1)//sy
                    if left<320 and top<224 and left+width>0 and top+height>0:visible.add(model)
                visible_primitives=sorted(set(part[2]for i in visible for part in asset['models'][i][4]if primitive_flags[part[2]]not in(3,4,5)))
                visible_size=sum(asset['primitives'][p][1]*asset['primitives'][p][2]for p in visible_primitives)
                frame_sets[key]=dict(video=video,epoch=key[0],ticket=key[1],records=count,models=ids,LZ_primitives=lz,decoded_bytes=size,
                    visible_models=sorted(visible),visible_LZ_primitives=visible_primitives,visible_decoded_bytes=visible_size,ring_specials=tags.count(0xdc20),
                    ordered_native_records=records,camera=[camx,camy],ring_phase=(c.word(slot+0x54)>>10)&7)
        return dict(video=video,native=c.word(0xfe04),mode=c.word(0x7b82),epoch=c.word(0x7b84),
            fault=c.word(0x7bac),counters=[long(a)for a in(0x7bb0,0x7bb4,0x7bb8,0x7bbc)],
            transport_command=c.word(0x7bce),
            slots=[[c.word(base+off)for off in(0,2,4,6,8,12,0x20)]for base in(0x3c00,0x4e00)],
            captured=[c.word(0x7b98),c.word(0x7b9a)],armed=[c.word(0x7ba0),c.word(0x7ba2)],
            presented=[c.word(0x7ba4),c.word(0x7ba6)])
    observations=[observe(-1)];bursts=0;ring=address('RingLoss')
    for video in range(frames):
        if busy and video%300==0:
            a=next(a for a in range(0xd940,0xf500,74)if not long(a))
            for i in range(74):c.byte(a+i,0)
            c.word(a,ring>>16);c.word(a+2,ring);c.word(a+16,c.word(0xd010))
            c.word(a+20,c.word(0xd014)-24);c.word(0xfe20,99);bursts+=1
        c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
        observations.append(observe(video))
        assert not observations[-1]['fault'],observations[-1]
    # The sole state serialization is after the complete measured window.
    ram=sdram_once(c);events=[]
    histogram=[]
    if os.environ.get('BOSS_GPU_STAGE') in ('hist','decodehist'):
        for model in range(128):
            ticks,calls=struct.unpack_from('>2H',ram,LOG_START+model*4)
            if calls:histogram.append(dict(model=model,ticks=ticks,calls=calls,milliseconds=ticks*8192/23000000*1000,saturated=ticks==65535 or calls==65535))
        histogram.sort(key=lambda row:row['ticks'],reverse=True)
    for i in range(16):
        values=list(struct.unpack_from('>8I',ram,LOG_START+i*32))
        ticket,epoch,start,ready,queued,flip,stage_ticks,stage_calls=values
        if os.environ.get('BOSS_GPU_STAGE') in ('hist','decodehist','pool','wordhits','purgehits','codecmisses') or ticket==0xffffffff or start==0xffffffff:continue
        matches=[o for o in observations if any(s[1]==epoch and s[2]==ticket for s in o['slots'])]
        finite=lambda v:v!=0xffffffff and 0<=v<=255
        events.append(dict(ticket=ticket,epoch=epoch,wdt=values[2:6],
            stage_ticks=stage_ticks,stage_calls=stage_calls,
            render_ticks_mod256=((ready-start)&255)if finite(start)and finite(ready)else None,
            queue_ticks_mod256=((queued-ready)&255)if finite(queued)and finite(ready)else None,
            flip_ticks_mod256=((flip-queued)&255)if finite(flip)and finite(queued)else None,
            native_observations=matches))
    report=dict(diagnostic_only=True,performance_acceptance=False,serializations_during_window=0,
        serializations_after_window=1,native_observer_installed=False,hardware_comm_sampled_during_window=False,frames=frames,encounter=encounter,
        busy=busy,bursts=bursts,main_capture=bool(os.environ.get('BOSS_GPU_MAIN_CAPTURE')),stage=os.environ.get('BOSS_GPU_STAGE'),allocation=allocation,wdt_tick_ms=8192/23000000*1000,
        wdt_wrap_ms=256*8192/23000000*1000,
        duration_limit='Modulo-256 edge deltas are valid only within the same finite ticket/epoch and below one 91ms wrap; longer stalls remain ambiguous.',
        overhead='Four SH2 phase stamps, timer setup, cloned dispatch and bootstrap-installed guard per rendered ticket; one cold bootstrap ROM copy before measurement. No native instrumentation or gameplay cartridge transfers. Overhead included, not subtracted.',
        supersedes='Old per-video serialized GPU phase profiles are invalid as causal evidence: their loader extension also overwrote live MM ROM at DF200 onward.',
        base_rom_sha256=hashlib.sha256(original).hexdigest(),instrumented_rom_sha256=hashlib.sha256(image).hexdigest(),
        events=events,histogram=histogram,word_fastpath_stats=[dict(zip(('unflipped_fail','unflipped_success','mirrored_fail','mirrored_success','failure_Xscale','failure_Yscale','failure_leftclip','failure_width'),struct.unpack_from('>8I',ram,LOG_START+cpu*128)))for cpu in(0,1)]if os.environ.get('BOSS_GPU_STAGE')=='wordhits'else None,particle_pool_stats=dict(zip(('max_count','sample_calls','reserved_calls','reserved_empty_calls'),struct.unpack_from('>4I',ram,LOG_START)))if os.environ.get('BOSS_GPU_STAGE')=='pool'else None,histogram_index_kind='primitive'if os.environ.get('BOSS_GPU_STAGE')=='decodehist'else'model',histogram_first_ticket=128 if histogram else None,
        codec_misses=[dict(primitive=i,misses=v)for i,v in enumerate(struct.unpack_from('>128I',ram,LOG_START))if v]if os.environ.get('BOSS_GPU_STAGE')=='codecmisses'else None,
        prepared_source_classes=dict(zip(('geometry_purge','resident_skip_eligible','cache_prefix_purge','cache_tail_purge','mutable_private_purge','other_source_purge'),struct.unpack_from('>6I',ram,LOG_START)))if os.environ.get('BOSS_GPU_STAGE')=='purgehits'else None,
        native_sealed_frame_sets=list(frame_sets.values()),native_max_LZ_working_set=max((f['decoded_bytes']for f in frame_sets.values()),default=None),
        native_max_visible_LZ_working_set=max((f['visible_decoded_bytes']for f in frame_sets.values()),default=None),observations=observations)
    suffix='-'+os.environ['BOSS_GPU_STAGE'] if os.environ.get('BOSS_GPU_STAGE') else ''
    tag=os.environ.get('BOSS_GPU_REPORT_TAG','')
    assert not tag or re.fullmatch(r'[A-Za-z0-9_-]+',tag),tag
    if tag:suffix+='-'+tag
    out=ROOT/f'TEMPfolder/boss-gpu-post-run-{encounter}-{"busy" if busy else "normal"}{suffix}.json'
    out.with_suffix('.sdram.bin').write_bytes(ram)
    out.write_text(json.dumps(report,indent=2));print(out)
    print(json.dumps(dict(events=len(events),native_updates=(observations[-1]['native']-observations[0]['native'])&65535,
        render_ticks=[e['render_ticks_mod256']for e in events],stage=os.environ.get('BOSS_GPU_STAGE'),stage_ticks=[e['stage_ticks']for e in events],stage_calls=[e['stage_calls']for e in events],histogram=histogram[:12],allocation=allocation)))
if __name__=='__main__':main(int(sys.argv[1]),int(sys.argv[2])if len(sys.argv)>2 else 1800,'--busy'in sys.argv)
