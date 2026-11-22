"""Execute exact periodic TTZ dirty-rectangle restoration on the original SH2."""
import ast,ctypes as C,hashlib,inspect,json,os,re,struct,subprocess,sys
from pathlib import Path
import test_sound as em
import test_world_palette_native as unit
R=Path(__file__).resolve().parents[1];T=R/'TEMPfolder/ttz-restore-unit';T.mkdir(exist_ok=True)
def main(region):
 rompath=Path(os.environ['ENGINE_TEST_ROM']);listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text();fn=int(re.search(r'^([0-9A-F]+)[^\n]*\bRestoreRect:',listing,re.M)[1],16);cmd=int(re.search(r'^([0-9A-F]+)[^\n]*\bCommand:',listing,re.M)[1],16)
 original=rompath.read_bytes();src=ast.literal_eval(ast.parse(inspect.getsource(unit.firmware)).body[0].body[0].value);src=src[:src.index('        org $06000600')]+f"""        org $0603F000
UnitMain:
        mov.l #${cmd:X},r1
        mov.w #$100,r0
        mov.w r0,@r1
        mov.l #$2603FE00,r7
UnitWait:
        mov.l @r7,r0
        tst r0,r0
        bt UnitWait
        mov.l #$24000200,r1
        mov.l #$5A5A5A5A,r0
        mov.w #30720,r2
UnitSeed:
        mov.l r0,@r1
        add #4,r1
        dt r2
        bf UnitSeed
        mov.l #$2603FE20,r4
        mov.l #${fn:X},r0
        jsr @r0
        nop
        mov.l #$2603FE00,r7
        mov #0,r0
        mov.l r0,@r7
        mov #1,r0
        mov.l r0,@(8,r7)
        bra UnitWait
        nop
        lits
""";(T/'unit.asm').write_text(src);res=subprocess.run([str(R/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+','TEMPfolder/ttz-restore-unit/unit.asm,TEMPfolder/ttz-restore-unit/unit.bin,,TEMPfolder/ttz-restore-unit/unit.lst'],capture_output=True);assert res.returncode==0,(res.stdout,res.stderr)
 payload=(T/'unit.bin').read_bytes();rom=bytearray(original)
 for start,end in((0x400,0x500),(0x500,0x504),(0x3f000,len(payload))):rom[0xa0000+start:0xa0000+end]=payload[start:end]
 struct.pack_into('>I',rom,0x3dc,len(payload));struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);em.test_rom=lambda:bytes(rom);c=em.Core(R/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);n=c.dll.retro_serialize_size();buf=C.create_string_buffer(n)
 def state():
  assert c.dll.retro_serialize(buf,n);raw=bytearray(buf.raw);p=12;d={}
  while p+5<n:
   k,z=struct.unpack_from('<BI',raw,p);p+=5;d[k]=(p,raw[p:p+z]);p+=z
  at,s=d[36];ram=bytearray(len(s));ram[::2]=s[1::2];ram[1::2]=s[::2];f=d[37][1];fb=bytearray(len(f));fb[::2]=f[1::2];fb[1::2]=f[::2];return raw,at,ram,fb
 xs=(-17,-1,0,1,3,4,7,15,16,175,176,180,184,188,189,191,192,193,195,319,500,509,511,512);ws=(1,4,7,8,16,17,20,24,28,40,44,64,128,184,188,192,196,320);cases=[(x,7,w,3)for x in xs for w in ws]+[(x,y,w,h)for x in(0,175,188,192,319,509)for w in(4,24,196)for y in(-17,-1,0,223,239,240)for h in(1,17)]
 texture=(R/'32x/generated/ttz-texture.bin').read_bytes();checked=fast=wrapped=0
 for x,y,w,h in cases:
  raw,at,ram,_=state();struct.pack_into('>3I',ram,0x3fe00,1,0,0);struct.pack_into('>IiiI',ram,0x3fe20,0,x,y,w<<16|h);sw=bytearray(len(ram));sw[::2]=ram[1::2];sw[1::2]=ram[::2];raw[at:at+len(ram)]=sw;assert c.dll.retro_unserialize(C.create_string_buffer(bytes(raw)),n);c.run(6);_,_,ram,fb=state();assert struct.unpack_from('>I',ram,0x3fe08)[0]==1
  expected=bytearray([0x5a])*(512*240);left=max(x,0)&~3;right=(min(x+w,512)+3)&~3;top=max(y,0);bottom=min(y+h,240)
  if left<right and top<bottom:
   if left%192+right-left<=192:fast+=1
   else:wrapped+=1
   for yy in range(top,bottom):
    for xx in range(left,right):expected[yy*512+xx]=texture[yy*192+xx%192]
  planes=[fb[base+512:base+512+512*240]for base in(0,131072)];assert expected in planes,('TTZ texture rectangle differs',x,y,w,h,[sum(a!=b for a,b in zip(expected,p))for p in planes]);checked+=len(expected)
 result=dict(passed=True,region=region,rom_sha256=hashlib.sha256(original).hexdigest(),cases=len(cases),framebuffer_bytes=checked,no_wrap_rectangles=fast,wrapped_rectangles=wrapped,period192=True,negative_clipping_and_right_bottom_edges=True,untouched_pixels_preserved=True,source_texture_sha256=hashlib.sha256(texture).hexdigest());(R/f'32x/generated/test-ttz-texture-restore-{region}.json').write_text(json.dumps(result,indent=2)+'\n');print('REPORT',json.dumps(result),flush=True)
if __name__=='__main__':
 try:main(sys.argv[1]if len(sys.argv)>1 else'auto');os._exit(0)
 except Exception:
  import traceback;traceback.print_exc();sys.stderr.flush();os._exit(1)
