"""Selected real native life awards, loss and placeholder survivor identity."""
import hashlib,json,os,sys,traceback
from pathlib import Path
from test_spring2 import Native,P,Q,O,address
ROOT=Path(__file__).resolve().parents[1]

def main():
    n=Native('auto');c=n.c;rows=[]
    for species in range(3,7):
        c.word(0xff84,1);c.byte(0xffe3,1);c.byte(0xfff6,species)
        c.byte(0xffe2,0);c.word(0xfe08,0);c.byte(0xfe12,3)
        c.word(0xfe20,99);c.byte(0xfe1b,0)
        n.call('CollectRing')
        assert c.word(0xfe20)==100 and c.byte(0xfe12)==4
        n.blank(O);c.byte(O+0x20,2);n.call('Pow_Checks',a0=O)
        assert c.byte(0xfe12)==5,'Extra-life monitor award'
        n.actor(P,1000,400);n.actor(Q,1040,400)
        n.long(P,address('SonicPlayer'));n.long(Q,address('TailsFollower'))
        c.byte(P+44,0);c.byte(Q+44,1);c.word(0xf500,6)
        for i in range(32):c.byte(0xf560+i,0)
        c.byte(address('f_lockctrl')&65535,0);c.byte(address('f_lockmulti')&65535,0)
        n.call('KillSonic',a0=P);n.call('Players_CheckDeathTakeover')
        assert c.byte(P+44)==1 and not n.readlong(Q) and c.byte(0xfe12)==5
        n.call('Combi_ResolveLeader',a0=P)
        assert n.readlong(0xa500)&255==species,'Survivor canonical species changed'
        c.byte(P+5,6);c.word(P+20,1400);c.word(0xf72e,800)
        n.call('GameOver',a0=P)
        assert c.byte(0xfe12)==4,'Last character death did not spend one life'
        rows.append(dict(character=species,ring_100_extra_life=True,monitor_extra_life=True,takeover_preserves_life_and_identity=True,final_death_spends_one_life=True))
    result=dict(passed=True,cases=rows,rom_sha256=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest(),performance_not_selected=True)
    (ROOT/'32x/generated/life-icon-life-awards-verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)

if __name__=='__main__':
    try:main()
    except BaseException:traceback.print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)
    os._exit(0)
