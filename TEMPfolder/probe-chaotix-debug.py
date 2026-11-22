exec(Path('TEMPfolder/probe-chaotix-compare.py').read_text().split("print('Boot'")[0].replace('c.run(240)','c.run(240)'))
def tap(b,n=2):c.buttons.add(b);c.run(2);c.buttons.clear();c.run(n)
tap(3,600)
p1=c.word(0xe034);p2=c.word(0xe036);print('Pointers',hex(p1),hex(p2),flush=True)
def pos():return [[c.word(p+8),c.word(p+12)]for p in(p1,p2)]
tap(3);print('Paused',pos(),flush=True);before=pos();c.buttons.add(7);c.run(12);c.buttons.clear();print('Right',before,pos(),flush=True);before=pos();c.buttons.update((4,8));c.run(12);c.buttons.clear();print('Up+C',before,pos(),flush=True);tap(3);print('Resume',hex(c.word(0xdfde)),pos(),flush=True);c.dll.retro_reset();c.run(240);print('Reset',hex(c.word(0xdfde)),hex(c.byte(0xffec)),flush=True);os._exit(0)
