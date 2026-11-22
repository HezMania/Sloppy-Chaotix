import sys,os
sys.path.insert(0,'tools')
import test_aa_32x as t
s=open('tools/test_aa_32x.py').read().replace('for _ in range(30):','for _ in range(180):').replace("if __name__=='__main__':","if False:")
exec(compile(s,'tools/test_aa_32x.py','exec'),t.__dict__)
try:print(t.busy('auto',int(sys.argv[1]),1,True),flush=True)
except Exception as e:print(e,flush=True)
os._exit(0)
