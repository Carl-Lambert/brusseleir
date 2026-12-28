# variante du a (ss03) : rond en droit, a deux etages en italique ; fractions automatiques (frac)
_nz=lambda ps:tr(ps,dx=-bb(ps)[0])
_b0=G['a'][0];_b1=_nz(A2 if os.environ.get('CURS') else A1);_w0,_w1=bb(_b0)[2],bb(_b1)[2]
VA={};VB={}
for _i,_c in enumerate('aàáâãäåāăą'):
    _v=chr(0xE030+_i);_e=G[_c][0][len(_b0):];VA[_c]=_v;VB[_v]=_c
    G[_v]=(_b1+tr(_e,dx=_w1-_w0 if _c=='ą' else (_w1-_w0)/2),True);BRG[_v]=sb_a=(4.5,5)
NU={};DE={}
for _d in '0123456789':
    NU[_d]=chr(0xE040+int(_d));DE[_d]=chr(0xE050+int(_d))
    G[NU[_d]]=(_nz(_pt(_d,.5,0,-20)),True);G[DE[_d]]=(_nz(_pt(_d,.5,0,0)),True)
    for _v in(NU[_d],DE[_d]):BRG[_v]=(3,3.5) if _d!='1' else (3.2,4);EPN[_v]=.74;EPB[_v]=.6
FB_='\ue05a';G[FB_]=(parse('M18.5,-40L0,0'),True);BRG[FB_]=(-1.6,-4.8);EPN[FB_]=.74;EPB[FB_]=.6
