from pathlib import Path
p=Path('tools/build_island_stage_config.py');s=p.read_text();a=s.index('output=compile_rows');b=s.index(" for side in('Primary'",a)
s=s[:a]+'''output=compile_rows(mapped,chunks);(ROOT/'artunc/Island Shared Full Rows.bin').write_bytes(output);pairs=bytearray();pair_ids={};headers=[]
 for at in range(0,len(output),512):
  pointers=[]
  for y in range(0,512,64):
   pair=output[at+y:at+y+64]
   if pair not in pair_ids:pair_ids[pair]=len(pairs);pairs.extend(pair)
   pointers.append(pair_ids[pair])
  headers.append(pointers)
 asset('Island_RowPairs','artunc/Island Shared Row Pairs.bin',bytes(pairs))
 archive.append('Island_Rows:')
 for i in range(len(headers)):archive.append(f'        dc.l Island_RowChunk{i}')
 for i,pointers in enumerate(headers):archive.extend((f'Island_RowChunk{i}:','        dc.l '+','.join(f'Island_RowPairs+{p}'for p in pointers)))
 packed=bytes(pairs)
''' +s[b:]
s=s.replace("print('Island native:',report)","print('Island native:',{k:v for k,v in report.items()if k!='source_tile_remap'})")
p.write_text(s)
row=Path('_inc/BBZ Coalesced Tile Row.asm').read_text();suffix=row[row.index('@stripe:'):row.index('        include "_inc/AA Full Background.asm"')]
suffix=suffix.replace('        andi.w #$78,d0\n        lsl.w #2,d0\n        adda.w d0,a0','        andi.w #$70,d0\n        lsr.w #2,d0\n        movea.l (a0,d0.w),a0')
prefix='''; Island-only exact64-byte row-pair dictionary. C700/C780 staging ownership unchanged.
Island_StreamPackedRow:
 movem.l d0-d7/a0-a6,-(sp)
 add.w 4(a3),d4
 add.w (a3),d5
 andi.w #$FFF0,d4
 andi.w #$FFF0,d5
 move.w d5,-(sp)
 addq.w #1,d6
 move.w d6,d3
 ori.w #$8000,d2
 movea.w d2,a6
 lea (Island_Rows).l,a2
 move.w d4,d0
 lsr.w #5,d0
 andi.w #$7C,d0
 movea.w (a4,d0.w),a3
 lea (v_ssz_dmascratch).w,a1
 lea (v_ssz_dmascratch+128).w,a5
'''
column=Path('_inc/MM Stream Tile Column.asm').read_text();tail=column[column.index('        move.w (sp)+,d4'):column.index('; Source staging')];tail=tail.replace('bsr.w MM_UploadStagedStrip','jsr (MM_UploadStagedStrip).l')
prefix2='''Island_StreamPackedColumn:
 movem.l d0-d7/a0-a6,-(sp)
 add.w 4(a3),d4
 add.w (a3),d5
 andi.w #$FFF0,d4
 andi.w #$FFF0,d5
 move.w d4,-(sp)
 addq.w #1,d6
 move.w d6,d3
 ori.w #$8000,d2
 movea.w d2,a6
 lea (Island_Rows).l,a2
 lea (v_ssz_dmascratch).w,a1
 lea (v_ssz_dmascratch+128).w,a5
 subq.w #1,d6
@block:
 move.w d4,d0
 lsr.w #5,d0
 andi.w #$7C,d0
 movea.w (a4,d0.w),a0
 move.w d5,d0
 lsr.w #7,d0
 andi.w #$FF,d0
 cmp.w -8(a4),d0
 blo.s @cell
 cmpi.w #4,-8(a4)
 bne.s @blank
 andi.w #3,d0
 bra.s @cell
@blank:
 moveq #0,d1
 bra.s @source
@cell:
 moveq #0,d1
 move.b (a0,d0.w),d1
@source:
 lsl.w #2,d1
 movea.l (a2,d1.w),a0
 move.w d4,d0
 andi.w #$70,d0
 lsr.w #2,d0
 movea.l (a0,d0.w),a0
 move.w d5,d0
 andi.w #$70,d0
 lsr.w #2,d0
 adda.w d0,a0
 move.w (a0),(a1)+
 move.w 32(a0),(a1)+
 move.w 2(a0),(a5)+
 move.w 34(a0),(a5)+
 addi.w #16,d4
 dbf d6,@block
'''
Path('_inc/Island Stream.asm').write_text(prefix+suffix+'\n'+prefix2+tail)
p=Path('_inc/Island Config.asm');p.write_text(p.read_text()+'\n include "_inc/Island Stream.asm"\n')
