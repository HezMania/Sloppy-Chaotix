"""Build a guarded RAM-queue diagnostic from byte-proven pinned source.

No release source or reserved transition storage is changed. The live fixture
installs the blob after settling, then writes the activation magic last.
"""
import hashlib,os,re,struct,subprocess
from pathlib import Path
from test_32x_sonic import address
R=Path(__file__).resolve().parents[1]
BASE=0xff7c00;MAGIC_AT=0xff7bf8;MAGIC=0x484f5451

def build(image,thunk_address=0x95000):
 queue=(R/'32x/boss-queue68k.asm').read_text();record=(R/'32x/egg-queue68k.asm').read_text()
 chunks=[('CB_Queue',queue[queue.index('CB_Queue:'):queue.index('CB_QueueParticleTick:')]),('CB_QueuePolygon',queue[queue.index('CB_QueuePolygon:'):queue.index('CB_QueueViewport:')]),('CB_SourceFrame',queue[queue.index('CB_SourceFrame:'):queue.index('CB_LoadResources:')]),('EB_Record',record[record.index('EB_Record:'):record.index('EB_QueueLostRing:')])]
 def names(code):return set(re.findall(r'^\s*((?:CB|EB)_\w+)\s*(?::|\s+equ\s+\*)',code,re.M))
 def assemble(code,origin,stem):
  defined=names(code);refs=set(re.findall(r'\b(?:CB|EB)_\w+\b',re.sub(r';[^\n]*','',code)));equates=[]
  for name in sorted(refs-defined):equates.append(f'{name}: equ ${address(name):X}')
  source=' include "Constants.asm"\n include "Variables.asm"\n'+'\n'.join(equates)+f'\n org ${origin:X}\n'+code
  stem.with_suffix('.asm').write_text(source)
  proc=subprocess.run([str(R/'asm68k.exe'),'/k','/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))+',,'+str(stem.with_suffix('.lst'))],capture_output=True)
  assert proc.returncode==0,(stem,proc.stdout.decode(errors='replace'),proc.stderr.decode(errors='replace'))
  return stem.with_suffix('.bin').read_bytes()
 proof=[]
 for i,(name,code)in enumerate(chunks):
  payload=assemble(code,address(name),R/f'TEMPfolder/hot-queue-cold-{os.getpid()}-{i}')
  assert image[address(name):address(name)+len(payload)]==payload,('Pinned source mismatch',name)
  proof.append(dict(label=name,bytes=len(payload),matches_pinned_rom=True))
 code='\n'.join(s for _,s in chunks);inside=names(code);counter=0
 inverse={'beq':'bne','bne':'beq','bcs':'bcc','bcc':'bcs','blo':'bhs','bhs':'blo','bhi':'bls','bls':'bhi','bpl':'bmi','bmi':'bpl','bgt':'ble','ble':'bgt','bge':'blt','blt':'bge','bvc':'bvs','bvs':'bvc'}
 def relocate(match):
  nonlocal counter
  op,target=match[1].lower(),match[2]
  if target in inside:return match[0]
  if op=='bsr':return f' jsr ({target}).l'
  if op=='bra':return f' jmp ({target}).l'
  assert op in inverse,op
  label=f'@hotFar{counter}';counter+=1
  return f' {inverse[op]}.s {label}\n jmp ({target}).l\n{label}:'
 code=re.sub(r'^\s*(b\w+)(?:\.[sw])?\s+((?:CB|EB)_\w+)\s*$',relocate,code,flags=re.M|re.I)
 stem=R/f'TEMPfolder/hot-boss-queue-{os.getpid()}';blob=assemble(code,BASE,stem)
 assert len(blob)<=1024,('Hot queue exceeds live RAM',len(blob))
 assert image[thunk_address:thunk_address+256]==b'\xff'*256
 original=address('CB_Queue');stolen=image[original:original+6];assert stolen==bytes.fromhex('082E00070005'),stolen.hex()
 trampoline=f''' move.w sr,-(sp)
 cmpi.l #${MAGIC:X},(${MAGIC_AT:X}).l
 bne.s Cold
 move.w (sp)+,ccr
 jmp (${BASE:X}).l
Cold:
 move.w (sp)+,ccr
 dc.b {','.join('$%02X'%x for x in stolen)}
 jmp (${original+6:X}).l
'''
 thunk=assemble(trampoline,thunk_address,R/f'TEMPfolder/hot-queue-thunk-{os.getpid()}');modified=bytearray(image);modified[thunk_address:thunk_address+len(thunk)]=thunk;modified[original:original+6]=struct.pack('>HI',0x4ef9,thunk_address)
 struct.pack_into('>H',modified,0x18e,sum(struct.unpack('>'+str((len(modified)-512)//2)+'H',modified[512:]))&65535)
 info=dict(diagnostic_only=True,source_rom_sha256=hashlib.sha256(image).hexdigest(),blob_bytes=len(blob),blob_sha256=hashlib.sha256(blob).hexdigest(),RAM_base=hex(BASE),activation_magic_address=hex(MAGIC_AT),native_entry=hex(original),cold_sections=proof,transition_installation_forbidden=True)
 return bytes(modified),blob,info

def install(core,blob):
 for i,b in enumerate(blob):core.byte((BASE&65535)+i,b)
 core.word(MAGIC_AT&65535,MAGIC>>16);core.word((MAGIC_AT+2)&65535,MAGIC)
