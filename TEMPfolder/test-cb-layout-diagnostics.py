import sys
sys.path.insert(0,'tools')
from build_cb_layout import check_layout_log
check_layout_log("x : Error : Symbol 'cb_test' not defined\n1 error(s)",{'cb_test'})
for text in ("x : Fatal error : overflow\n", "x : Error : Illegal value (9)\n1 error(s)",
             "x : Error : Symbol 'other' not defined\n1 error(s)",
             "x : Error : Symbol 'cb_test' not defined\n2 error(s)"):
    try:check_layout_log(text,{'cb_test'})
    except RuntimeError:pass
    else:raise AssertionError(text)
print('PASS expected CB labels accepted; unexpected/fatal/illegal/truncated diagnostics rejected')
