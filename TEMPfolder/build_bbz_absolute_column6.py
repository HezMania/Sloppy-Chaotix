import os,re,struct,sys
from pathlib import Path
ROOT=Path('.').resolve();sys.path.insert(0,str(ROOT/'tools'));os.environ['ENGINE_TEST_LISTING']=str(ROOT/'TEMPfolder/world-release6.lst');from test_32x_sonic import address
pad=0x158000;rom=bytearray((ROOT/'TEMPfolder/world-release6.32x').read_bytes());assert rom[pad:pad+0x2800]==bytes([255])*0x2800
src=(ROOT/'_inc/BBZ Dictionary Stream.asm').read_text();col=src[src.index('BBZ_StreamDictionaryColumn:'):src.index('BBZ_StreamDictionaryColumnCompact:')].replace('BBZ_StreamDictionaryColumn:','BBZ_AbsoluteColumn:').replace('BBZ_TileRows1','BBZ_AbsoluteHeaders').replace(' bne.w BBZ_StreamDictionaryColumnCompact',' beq.s @act0\n jmp (BBZ_StreamDictionaryColumnCompact).l\n@act0:').replace(' move.l #BBZ_SharedRowPairs,d2\n','').replace('lsr.w #3,d0','lsr.w #2,d0').replace(' move.w (a0,d0.w),d1\n movea.l d2,a0\n adda.w d1,a0',' movea.l (a0,d0.w),a0')
asm=' include "Constants.asm"\n include "Variables.asm"\n include "Macros.asm"\n'+f'BBZ_StreamDictionaryColumnCompact equ ${address("BBZ_StreamDictionaryColumnCompact"):X}\nMM_UploadStagedStrip equ ${address("MM_UploadStagedStrip"):X}\nBBZ_SharedRowPairs equ ${address("BBZ_SharedRowPairs"):X}\n org ${pad:X}\n'+col
text=(ROOT/'_inc/BBZ Dictionary Archive.asm').read_text();headers=re.findall(r'^BBZ_Dict1_(\d+):\n\s*dc.w ([^\n]+)',text,re.M);assert len(headers)==94
asm+='BBZ_AbsoluteHeaders:\n'
for k in range(0,len(headers),4):asm+=' dc.l '+','.join('BBZ_AbsoluteHeader'+i for i,_ in headers[k:k+4])+'\n'
for i,values in headers:asm+='BBZ_AbsoluteHeader'+i+': dc.l '+','.join('BBZ_SharedRowPairs+'+x for x in values.split(','))+'\n'
(ROOT/'TEMPfolder/bbz-absolute-column6.asm').write_text(asm)
