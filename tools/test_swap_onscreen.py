"""Selected groups 1/2: A swaps require the follower inside the viewport."""
import hashlib,json,os,sys,traceback
from pathlib import Path
from test_spring2 import Native,P,Q,address
ROOT=Path(__file__).resolve().parents[1]

def main():
    n=Native('auto');c=n.c;rows=[]
    for mode,choice in [(1,0),(3,0),(5,0),*[(1,i)for i in range(3,7)]]:
        for cx,cy in [(800,500),(12000,6000),(0x9100,0x8100)]:
            for dx,dy,allowed in [(0,0,True),(319,223,True),(160,112,True),(-1,112,False),(320,112,False),(160,-1,False),(160,224,False),(-640,-448,False)]:
                c.word(0xff84,mode);c.byte(0xffe3,0);c.byte(0xfff6,choice)
                c.byte(0xf600,12);c.word(0xfe08,0);c.word(0xfffa,0)
                c.word(0xfe10,0x100);c.word(0xf700,cx);c.word(0xf704,cy)
                c.byte(address('f_lockctrl')&65535,0);c.byte(address('f_lockmulti')&65535,0)
                for i in range(32):c.byte(0xf560+i,0)
                n.actor(P,cx+160,cy+112);n.actor(Q,(cx+dx)&65535,(cy+dy)&65535)
                n.long(P,address('SonicPlayer'));n.long(Q,address('TailsFollower'))
                c.byte(P+44,mode>>1&1);c.byte(Q+44,1-(mode>>1&1))
                c.word(0xf500,6);c.byte(0xf605,0x40)
                before=n.snapshot(P),n.snapshot(Q)
                n.call('Players_CheckLeaderSwap')
                if allowed:
                    assert c.word(P+16)==(cx+dx)&65535 and c.word(P+20)==(cy+dy)&65535
                    assert c.byte(P+44)==before[1][44]
                else:
                    assert (n.snapshot(P),n.snapshot(Q))==before,('Offscreen swap',mode,choice,cx,cy,dx,dy)
                    # A new press after the follower returns permits swapping.
                    c.word(Q+16,(cx+80)&65535);c.word(Q+20,(cy+80)&65535)
                    n.call('Players_CheckLeaderSwap')
                    assert c.word(P+16)==(cx+80)&65535 and c.byte(P+44)==before[1][44]
                rows.append(dict(mode=mode,choice=choice,camera=[cx,cy],follower_offset=[dx,dy],swap_allowed=allowed,passed=True))
    rom=Path(os.environ['ENGINE_TEST_ROM']).read_bytes()
    assert len(rom)==0x400000
    assert int.from_bytes(rom[0x18e:0x190],'big')==sum(int.from_bytes(rom[i:i+2],'big')for i in range(512,len(rom),2))&65535
    result=dict(passed=True,selected_groups=[1,2],cases=rows,case_count=len(rows),rom_sha256=hashlib.sha256(rom).hexdigest(),viewport=[320,224],visibility_rule='Follower center within current viewport',interaction_and_timing_tests_not_selected=True)
    (ROOT/'32x/generated/swap-onscreen-verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print('PASS',len(rows),'visibility cases; offscreen return checks passed',flush=True)

if __name__=='__main__':
    try:main()
    except BaseException:traceback.print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)
    os._exit(0)
