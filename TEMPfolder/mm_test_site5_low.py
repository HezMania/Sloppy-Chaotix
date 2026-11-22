import sys,types,os,json
sys.path.insert(0,'tools');import test_mm_grounded_busy as g
old=((1904,1347),(1482,512),(2472,111),(3306,1055),(3744,1055));new=old[:-1]+((1769,159),);cs=list(g.t.busy.__code__.co_consts);assert cs.count(old)==1;cs[cs.index(old)]=new;g.t.busy=types.FunctionType(g.t.busy.__code__.replace(co_consts=tuple(cs)),g.t.busy.__globals__);g.SITES[5]=dict(camera=(1769,159),x=1929,y=239,kind=0x220,subtype=2,reference=(1929,264));print(json.dumps(g.scenario(5,int(sys.argv[1]),int(sys.argv[2]),sys.argv[3])),flush=True);os._exit(0)
