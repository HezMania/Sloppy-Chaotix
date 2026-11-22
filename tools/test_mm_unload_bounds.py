"""Independent original point-boundary oracle for MM native lifetime helpers."""
import hashlib,json,os,random,struct,subprocess,sys,traceback
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import test_mm_32x as t
ROOT=Path(__file__).resolve().parents[1]
def scenario(region='auto'):
 path=t.ROM.resolve();image=path.read_bytes();source=(ROOT/'_inc/MM Objects.asm').read_text();source=source[source.index('MM_SetSpawnBounds:'):source.index('MM_ChildDisplay:')]
 asm='''v_screenposx equ $FFFFF700
v_screenposy equ $FFFFF704
MM_SourceBoundsValid equ $FFFF9F41
MM_SourceBounds equ $FFFF9F42
MM_SourceCamera equ $FFFF9F4A
obX equ $10
obY equ $14
 org $7F000
 jmp (MM_Unload).l
 jmp (MM_UnloadCurrent).l
 jmp (MM_UnloadOuter).l
 jmp (MM_ShouldSpawnPlacement).l
'''+source+'\nMM_Delete:moveq #1,d6\n rts\n'
 stem=ROOT/f'TEMPfolder/mm-unload-oracle-{region}';stem.with_suffix('.asm').write_text(asm)
 p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not p.returncode,p.stdout+p.stderr
 payload=stem.with_suffix('.bin').read_bytes();b=bytearray(image);assert set(b[0x7f000:0x7f000+len(payload)])=={255};b[0x7f000:0x7f000+len(payload)]=payload;struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);diag=stem.with_suffix('.32x');diag.write_bytes(b);old=t.ROM;t.ROM=diag
 c=t.core(region,1,0,2);t.ROM=old;c.byte(0xf744,1)
 for a in(0xd000,0xd4a0):t.long(c,a,t.address('TTZ_Return'))
 c.run(4)
 for a in range(0xd940,0xf500,74):t.blank(c,a)
 hook=''' org $FFFFA380
 movem.l d0-d7/a0-a6,-(sp)
 move.w ($FFFFA35C).w,d5
 cmp.w ($FFFFA35E).w,d5
 beq.s done
 move.w d5,($FFFFA35E).w
 movea.l ($FFFFA30E).w,a0
 movea.l ($FFFFA30A).w,a5
 move.w #$1357,d2
 move.w #$2468,d4
 moveq #0,d6
 move.w #$BEEF,d7
 jsr (a5)
 move.w d6,($FFFFA350).w
 move.w d7,($FFFFA352).w
 move.l a0,($FFFFA354).w
 move.w d0,($FFFFA358).w
 move.w d2,($FFFFA360).w
 move.w d4,($FFFFA362).w
 move.w d5,($FFFFA35A).w
done:
 movem.l (sp)+,d0-d7/a0-a6
 rts
''';stem.with_suffix('.asm').write_text(hook);p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not p.returncode,p.stdout+p.stderr
 for i,v in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa380+i,v)
 t.long(c,0xd000+127*74,0xffffa380)
 def bounds(cam,axis,outer=False):
  half,back,extra=(160,320,160)if axis==0 else(112,224,112)
  center=(cam+half)&65535;lo=max(center-back,0);hi=(center+back)&65535
  if outer:lo=max(lo-back,0);hi=(hi+extra)&65535
  return lo,hi
 def inside(point,cam,outer=False):return all(((p-bounds(v,a,outer)[0])&65535)<=((bounds(v,a,outer)[1]-bounds(v,a,outer)[0])&65535)for a,(p,v)in enumerate(zip(point,cam)))
 def query(kind,cam,origin,current):
  o=0xa330 if kind==3 else 0xe158;c.word(0xf700,cam[0]);c.word(0xf704,cam[1]);c.word(o+0x34,origin[0]);c.word(o+0x36,origin[1]);c.word(o+16,current[0]);c.word(o+20,current[1]);c.word(o,current[0]) if kind==3 else None;c.word(o+2,current[1]) if kind==3 else None;t.long(c,0xa30e,0xffff0000|o);t.long(c,0xa30a,0x7f000+kind*6);token=(c.word(0xa35c)+1)&65535;c.word(0xa35c,token)
  for _ in range(4):
   c.run(1)
   if c.word(0xa35a)==token:break
  assert c.word(0xa35a)==token
  assert c.word(0xa352)==0xbeef and (c.word(0xa354)<<16|c.word(0xa356))==0xffff0000|o
  if kind==3:assert c.word(0xa360)==0x1357 and c.word(0xa362)==0x2468
  return bool(c.word(0xa358 if kind==3 else 0xa350))
 cases=0;rng=random.Random(0x4d4d)
 cams=[(n,n)for n in(0,1,111,112,113,159,160,161,319,320,1000,4095,8191,65375,65376,65535)]+[(rng.randrange(65536),rng.randrange(65536))for _ in range(8)]
 for cam in cams:
  for kind in range(4):
   outer=kind==2;xb=bounds(cam[0],0,outer);yb=bounds(cam[1],1,outer);mid=((xb[0]+((xb[1]-xb[0])&65535)//2)&65535,(yb[0]+((yb[1]-yb[0])&65535)//2)&65535)
   points=[mid]+[((x+d)&65535,mid[1])for x in xb for d in(-1,0,1)]+[(mid[0],(y+d)&65535)for y in yb for d in(-1,0,1)]+[(rng.randrange(65536),rng.randrange(65536))for _ in range(3)]
   for point in points:
    for origin,current in((point,point),(point,mid),(mid,point)):
     expected=not((inside(origin,cam)or inside(current,cam))if kind==0 else inside((current[0],current[1]&8191)if kind==3 else current,cam,outer))
     actual=query(kind,cam,origin,current);assert actual==expected,(kind,cam,origin,current,actual,expected,xb,yb,[c.word(a)for a in(0xf700,0xf704,0x9f42,0x9f44,0x9f46,0x9f48,0x9f4a,0x9f4c)]);cases+=1
 report=dict(region=region,source_rom_path=str(path),source_rom_sha256=hashlib.sha256(image).hexdigest(),diagnostic_rom_path=str(diag),diagnostic_rom_sha256=hashlib.sha256(diag.read_bytes()).hexdigest(),helper_source_sha256=hashlib.sha256(source.encode()).hexdigest(),native_cases=cases,inclusive_edges=True,all_word_wrap=True,camera_clamps=True,preserved_d7_a0=True,three_source_lifetime_policies=True,loader_scan_registers_preserved=True)
 (ROOT/f'32x/generated/test-mm-unload-bounds-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
 assert path.read_bytes()==image
if __name__=='__main__':
 try:scenario(sys.argv[1]if len(sys.argv)>1 else'auto');os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
