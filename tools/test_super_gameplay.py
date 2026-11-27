"""Selected Super gameplay controls, protection, swaps, deaths and transitions."""
import sys,os,subprocess,json,traceback
import test_super_sonic as t

def call(c,name,actor=0xd000):
 original=c.word(0xd000)<<16|c.word(0xd002)
 code=f''' org $FFFFA300
 move.l #${original:X},(a0)
 movem.l d0-d7/a0-a6,-(sp)
 lea (${0xffff0000+actor:X}).l,a0
 lea ($FFFFA400).l,a2
 jsr (${t.address(name):X}).l
 movem.l (sp)+,d0-d7/a0-a6
 jmp (${original:X}).l
'''
 stem=t.OUT/f'super-event-{os.getpid()}';stem.with_suffix('.asm').write_text(code)
 p=subprocess.run([str(t.ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert p.returncode==0
 for i,v in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa300+i,v)
 t.put(c,0xd000,0xffffa300);c.run(4)
def swap(c):
 tag=c.byte(0xd02c);c.word(0xf500,6);c.word(0xd4b0,c.word(0xd010)+32);c.word(0xd4b4,c.word(0xd014));c.word(0xd4d4,0);c.byte(0xd4a5,2);c.byte(0xd4d3,0);t.tap(c,1)
 assert c.byte(0xd02c)!=tag,('Leader swap',tag,c.byte(0xd02c),c.word(0xf500))
def main():
 results=[];c=t.boot(0,1,0x200,2);c.byte(0xfe57,0);c.word(0xfe20,49);t.tap(c,8);c.run(6);t.tap(c,8);assert not c.byte(0xf7f4);c.run(120);results.append('49 rings rejected')
 c.byte(0xf7f2,1);t.transform(c,50);assert not c.byte(0xfe57) and c.byte(0xf7f2)==1;results.append('50 rings / second jump / no Emeralds; independent blue-ring state')
 assert c.word(0xf760)==0xA00 and c.word(0xf762)==0x30
 c.buttons={8};c.run(1);velocity=c.word(0xd01a);velocity=velocity-65536 if velocity&32768 else velocity;assert velocity < -0x600,('Super jump',velocity);c.buttons.clear();c.run(120);results.append('enhanced speed parameters and actual high jump')
 rings=c.word(0xfe20);call(c,'HurtSonic');assert c.byte(0xd005)==2 and c.word(0xfe20)==rings;results.append('leader protected from damage')
 t.tap(c,3);age=c.word(0xf7fa);rings=c.word(0xfe20);assert c.word(0xf63a);c.run(120);assert c.word(0xf7fa)==age and c.word(0xfe20)==rings;t.tap(c,3);results.append('pause stops ring drain')
 swap(c);assert c.byte(0xf7f4) and c.byte(0xd4cc)+1==c.byte(0xf7f4);rings=c.word(0xfe20);call(c,'HurtSonic',0xd4a0);assert c.byte(0xd4a5)==2 and c.word(0xfe20)==rings;results.append('Super identity and protection follow follower after A swap')
 swap(c);assert c.byte(0xd02c)+1==c.byte(0xf7f4);results.append('swap back retains Super')
 # Returning to the hub uses the normal level transaction and resets Super.
 t.enter_stage(c,0x800);assert not c.byte(0xf7f4) and c.byte(0xd005)==2;results.append('hub transition clears Super')
 t.enter_stage(c,0x200);t.transform(c,100);call(c,'KillSonic');c.run(5);assert not c.byte(0xf7f4);assert c.byte(0xd005)==2;results.append('death reverts Super and surviving partner takes over')
 t.enter_stage(c,0x200);c.byte(0xffe3,1);c.byte(0xfff6,1);c.word(0xff84,1);t.enter_stage(c,0x200);t.transform(c,100);t.tap(c,3);t.tap(c,0);c.run(480);assert c.byte(0xf600)==4 and not c.byte(0xf7f4);results.append('paused B returns to title with Super cleared')
 solo=t.boot(0,0,0x200,2,solo=True);solo.word(0xfe20,50);t.tap(solo,1);solo.run(6);t.tap(solo,1);assert solo.byte(0xf7f4);results.append('solo A second jump transforms')
 spin=t.boot(0,1,0x200,2);t.transform(spin,100);spin.buttons={5};spin.run(6);spin.buttons={5,8};spin.run(2);spin.buttons={5};spin.run(2);assert spin.byte(0xd02d);spin.buttons.clear();speeds=[]
 for _ in range(4):spin.run(1);v=spin.word(0xd01c);speeds.append(abs(v-65536 if v&32768 else v))
 assert max(speeds)>=0xAE0,('Super spindash release',speeds);results.append('original Sonic2 Super spindash release boost')
 for choice in(2,3,4,5,6):
  clone=t.boot(0,choice,0x200,2);swap(clone);clone.word(0xfe20,100);t.tap(clone,8);clone.run(6);t.tap(clone,8);assert not clone.byte(0xf7f4),('Non-Sonic transformed',choice)
 results.append('Knuckles and all four placeholders cannot transform')
 (t.OUT/'super-gameplay.json').write_text(json.dumps(dict(rom_sha256=t.hashlib.sha256(t.ROM.read_bytes()).hexdigest(),passed=True,checks=results),indent=2));print(json.dumps(results),flush=True)
if __name__=='__main__':
 try:main()
 except BaseException:traceback.print_exc();sys.stdout.flush();os._exit(1)
 sys.stdout.flush();os._exit(0)
