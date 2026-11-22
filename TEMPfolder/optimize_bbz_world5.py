from pathlib import Path
p=Path('tools/build_bbz_row_dictionary.py');s=p.read_text();old="for i,one in enumerate(h):asm.extend((f'BBZ_Dict{n}_{i}:','        dc.w '+','.join(str(v//64)for v in one)))";assert old in s
s=s.replace(old,"""for i,one in enumerate(h):
   # Stage1's entire pair set fits a positive signed-word byte offset.
   # Its hot native leaf avoids the index conversion on every stripe.
   if n==1:assert max(one)<=32767
   asm.extend((f'BBZ_Dict{n}_{i}:','        dc.w '+','.join(str(v if n==1 else v//64)for v in one)))""")
p.write_text(s)
p=Path('_inc/BBZ Dictionary Stream.asm');s=p.read_text();split=s.index('BBZ_StreamDictionaryColumn:');row=s[:split];col=s[split:];row=row[row.index('BBZ_StreamDictionaryRow:'):]
head='; Exact BBZ64-byte row pairs. Stage1 uses signed byte offsets; other stages use pair indices.\n'
parts=[]
for kind,body in [('Row',row),('Column',col)]:
 label='BBZ_StreamDictionary'+kind
 fast=body
 select=''' moveq #0,d0
 move.b (v_act).w,d0
 lsl.w #2,d0
 lea (BBZ_TileRows).l,a2
 movea.l (a2,d0.w),a2'''
 assert select in fast
 fast=fast.replace(select,' lea (BBZ_TileRows1).l,a2\n move.l #BBZ_SharedRowPairs,d2',1)
 old=''' moveq #0,d1
 move.w (a0,d0.w),d1
 lsl.l #6,d1
 lea (BBZ_SharedRowPairs).l,a0
 adda.l d1,a0'''
 # Row has aligned indentation; normalize just matching lookup block.
 import re
 pat=r'(?m)^\s*moveq #0,d1\n\s*move.w \(a0,d0.w\),d1\n\s*lsl.l #6,d1\n\s*lea \(BBZ_SharedRowPairs\).l,a0\n\s*adda.l d1,a0'
 fast,n=re.subn(pat,'\n move.w (a0,d0.w),d1\n movea.l d2,a0\n adda.w d1,a0',fast);assert n==1
 fast=fast.replace(label+':',label+':\n tst.b (v_act).w\n bne.w '+label+'Compact',1)
 compact=body.replace(label+':',label+'Compact:',1)
 compact=compact.replace('movea.w d2,a6','movea.w d2,a6\n move.l #BBZ_SharedRowPairs,d2',1)
 compact=compact.replace('lea (BBZ_SharedRowPairs).l,a0','movea.l d2,a0')
 parts.extend([fast,compact])
p.write_text(head+'\n'.join(parts))
# Keep all old-zone collision-builder dispatch timings unchanged.
p=Path('_incObj/sub BuildCollisionCandidates.asm');b=p.read_bytes();s=b.decode('latin1').replace('\r\n','\n');old='''        cmpi.b #id_WORLD,(v_zone).w
        beq.w BuildCollisionCandidatesAA ; Same exact protected-ring rules; no MM size-cache RAM.
        cmpi.b #id_CTZ,(v_zone).w
        bhs.w BuildCollisionCandidatesNormal''';assert old in s
s=s.replace(old,'''        cmpi.b #id_CTZ,(v_zone).w
        bhs.w BuildCollisionCandidatesLateZones''')
s+='''\nBuildCollisionCandidatesLateZones:
        cmpi.b #id_WORLD,(v_zone).w
        beq.w BuildCollisionCandidatesAA ; Protected-ring rules without MM size-cache RAM.
        bra.w BuildCollisionCandidatesNormal
''';p.write_bytes(s.replace('\n','\r\n').encode('latin1'))
