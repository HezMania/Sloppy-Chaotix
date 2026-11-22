import os,sys,struct,subprocess,re,bisect,json
from pathlib import Path
r=Path.cwd();sys.path.insert(0,'tools');os.environ.update(MM_TEST_ROM=str(r/'TEMPfolder/mm-unroll31.32x'),ENGINE_TEST_LISTING=str(r/'TEMPfolder/mm-unroll31.lst'),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-unroll31-sh2.lst'));import test_mm_32x as t
raw=bytearray(t.ROM.read_bytes());vb=t.address('VBla_08');print('VB',hex(vb),raw[vb:vb+6].hex(),flush=True);assert raw[vb:vb+2]==b'\x4e\xb9'
asm=f''' org $7F000
 movem.l d0/a0,-(sp)
 move.l 10(sp),d0
 lsr.l #7,d0
 andi.w #$7FE,d0
 lea ($FF6C00).l,a0
 addq.w #1,(a0,d0.w)
 movem.l (sp)+,d0/a0
 rte
 org $7F060
 move.w #$8014,($C00004).l
 jsr (${t.address('Mars_ConsumeFrame'):X}).l
 jmp (${vb+6:X}).l
'''
stem=r/'TEMPfolder/mm-pc-hints';stem.with_suffix('.asm').write_text(asm);p=subprocess.run([str(r/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not p.returncode,p.stdout
code=stem.with_suffix('.bin').read_bytes();assert raw[0x7f000:0x7f000+len(code)]==b'\xff'*len(code);raw[0x7f000:0x7f000+len(code)]=code;struct.pack_into('>HI',raw,t.address('HBlank'),0x4ef9,0x7f000);struct.pack_into('>HI',raw,vb,0x4ef9,0x7f060);struct.pack_into('>H',raw,0x18e,sum(struct.unpack('>'+str((len(raw)-512)//2)+'H',raw[512:]))&65535);stem.with_suffix('.32x').write_bytes(raw);t.ROM=stem.with_suffix('.32x');old=t.core;cores=[]
def core(*a,**kw):
 c=old(*a,**kw);cores.append(c)
 for x in range(0x6c00,0x7400):c.byte(x,0)
 c.word(t.address('v_hbla_hreg')&65535,0x8a07)
 run=c.run;n=0;ring=t.address('RingLoss')
 def wrapped(count):
  nonlocal n
  if count==1 and sum((c.word(x)<<16|c.word(x+2))==ring for x in range(0xd940,0xf500,74))>=20:
   n+=1
   if n==65:
    counts=[c.word(0x6c00+i*2)for i in range(1024)];Path('TEMPfolder/mm-hint-64.json').write_text(json.dumps(counts))
  return run(count)
 c.run=wrapped;return c
t.core=core
try:t.busy('auto',0,1,False,30,0)
except AssertionError as e:print('BUSY',str(e)[:700],flush=True)
labels=sorted((int(a,16),n)for a,n in re.findall(r'^([0-9A-F]{8})[^;\n]*?\b([A-Za-z_]\w*):',t.LIST.read_text(),re.M))
counts=json.loads(Path('TEMPfolder/mm-hint-64.json').read_text());rows=[]
for i,v in enumerate(counts):
 if not v:continue
 pc=i*256;name=max((a for a in labels if a[0]<=pc),default=(0,'NONE'));rows.append((v,hex(pc),name))
print('HIST',sorted(rows,reverse=True)[:35],flush=True);os._exit(0)


