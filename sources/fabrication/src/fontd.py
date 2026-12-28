import sys,struct,ctypes as C,time
from ctypes import c_void_p as V,c_double as D,c_int,c_bool
S,DST=sys.argv[1],sys.argv[2]
sys.argv=['build.py',S,DST]
exec(open(S+'/src/build.py').read())
import os
# symboles deja presents dans le fichier .ai
old('/',[174],530.4);old('$',[85,27,28],684.4);old('€',[92,32,33],684.4);old('¥',[7,34,35],685.27);old('§',[87,88],606)
for w in ['ÂA^','ËE¨','ÎI^','ÏI¨','ÔO^','ÙU`','ÛU^']:comp(*w)
for c in G:
    ps,n=G[c];G[c]=(tr(ps,dx=-bb(ps)[0]),n)
import unicodedata
exec(open(S+'/src/graisse.py').read())
exec(open(S+'/src/signes11.py').read())
# --- CoreGraphics : trait -> contour fusionne
cg=C.CDLL('/System/Library/Frameworks/CoreGraphics.framework/CoreGraphics')
class P(C.Structure):_fields_=[('x',D),('y',D)]
class El(C.Structure):_fields_=[('t',c_int),('p',C.POINTER(P))]
def fn(n,r,*a):f=getattr(cg,n);f.restype=r;f.argtypes=a;return f
mk=fn('CGPathCreateMutable',V);mv=fn('CGPathMoveToPoint',None,V,V,D,D);ln=fn('CGPathAddLineToPoint',None,V,V,D,D)
cv=fn('CGPathAddCurveToPoint',None,V,V,D,D,D,D,D,D);cl=fn('CGPathCloseSubpath',None,V)
stroke=fn('CGPathCreateCopyByStrokingPath',V,V,V,D,c_int,c_int,D);norm=fn('CGPathCreateCopyByNormalizing',V,V,c_bool)
union=fn('CGPathCreateCopyByUnioningPath',V,V,V,c_bool)
CB=C.CFUNCTYPE(None,V,C.POINTER(El));app=fn('CGPathApply',None,V,V,CB)
K=16
import math;ITA=math.tan(math.radians(float(os.environ.get('ITA','0')))) # italique : le trace est penche avant l'epaisseur
DROITS='©®←→↑↓•¤◊∞+−=×÷±≠≈≤≥<>¬' # signes qui restent droits en italique
def dcl(c):b=bb(G[c][0]);return -((b[1]+b[3])/2+15)*ITA # decalage d'un signe droit selon sa hauteur
def _bez(q,s,t):
    P=[q]+list(s[1:]);
    while len(P)>1:P=[tuple(a[k]+(b[k]-a[k])*t for k in(0,1)) for a,b in zip(P,P[1:])]
    return P[0]
def _rev(c):
    P=[s[-1] for s in c];o=[('M',P[-1])]
    for i in range(len(c)-1,0,-1):o.append((c[i][0],)+tuple(c[i][1:-1][::-1])+(P[i-1],))
    return o
def _rogne(c,d):
    # retire la longueur d au debut du trait
    q,s=c[0][1],c[1];L=[_bez(q,s,i/200) for i in range(201)];a=[0]
    for u,v in zip(L,L[1:]):a.append(a[-1]+math.hypot(v[0]-u[0],v[1]-u[1]))
    if a[-1]<3*d:return c
    t=next(i for i,x in enumerate(a) if x>=d)/200
    if s[0]=='L':return[('M',_bez(q,s,t))]+c[1:]
    p0,p1,p2,p3=q,*s[1:];m=lambda a,b:tuple(a[k]+(b[k]-a[k])*t for k in(0,1))
    a1,b1,c1=m(p0,p1),m(p1,p2),m(p2,p3);a2,b2=m(a1,b1),m(b1,c1)
    return[('M',m(a2,b2)),('C',b2,c1,p3)]+c[2:]
def _net(c):
    # poignee posee sur son propre point : on la sort un peu, dans la meme direction ; courbe toute droite : un segment
    o=[c[0]];q=c[0][1]
    for s in c[1:]:
        if s[0]=='C':
            a,b,e=s[1:];n=lambda u,v:math.hypot(u[0]-v[0],u[1]-v[1]);l=n(e,q)
            ec=lambda p:abs((e[0]-q[0])*(p[1]-q[1])-(e[1]-q[1])*(p[0]-q[0]))/l if l else 9e9
            if ec(a)<.15*K and ec(b)<.15*K:s=('L',e)
            else:
                if n(a,q)<.02*l:a=tuple(q[k]+.12*(b[k]-q[k]) for k in(0,1))
                if n(b,e)<.02*l:b=tuple(e[k]+.12*(a[k]-e[k]) for k in(0,1))
                s=('C',a,b,e)
        o.append(s)
        if s[0]!='Z':q=s[-1]
    return o
def _futs(R,hy):
    # un fut droit qui continue la partie droite d'un autre trait : un seul fut d'un bout a l'autre, la courbe vient s'y poser
    for A in list(R):
        for inv in(0,1):
            if A[2] or not any(A is r for r in R):continue
            c=_rev(A[0]) if inv else A[0]
            if len(c)!=2 or c[1][0]!='L':continue
            V,E=c[0][1],c[1][1];ok=False
            for B in R:
                if B is A or B[2] or abs(B[1]-A[1])>.01:continue
                b=B[0]
                for m in range(1,len(b)-1):
                    if hy(b[m][-1],V)>.6*K:continue
                    for r in(0,1):
                        d=_rev(b) if r else b;g=len(b)-1-m if r else m
                        if d[g+1][0]!='L' or len(d)!=g+2:continue
                        T=d[g+1][1];l=hy(E,T)
                        if l<hy(E,V) or abs((T[0]-E[0])*(V[1]-E[1])-(T[1]-E[1])*(V[0]-E[0]))/l>.6*K:continue
                        B[0]=d[:g+1];A[0]=[('M',E),('L',T)];ok=True;break
                    if ok:break
                if ok:break
def jonctions(rec):
    """Deux bouts ronds exactement superposes se croisent sans fin et laissent un bord dentele :
    les traits qui se suivent n'en font qu'un, ceux qui butent sur un autre s'arretent juste dedans."""
    R=[[list(c),w,any(s[0]=='Z' for s in c)] for c,w in rec];eps=1.2*K;hy=lambda a,b:math.hypot(a[0]-b[0],a[1]-b[1])
    for r in R:r[0]=_net(r[0])
    _futs(R,hy)
    go=True
    while go:
        go=False
        for i in range(len(R)):
            for j in range(i+1,len(R)):
                A,B=R[i],R[j]
                if A[2] or B[2] or abs(A[1]-B[1])>.01:continue
                for ra in(0,1):
                    for rb in(0,1):
                        a=_rev(A[0]) if ra else A[0];b=_rev(B[0]) if rb else B[0]
                        if not go and hy(a[-1][-1],b[0][1])<eps*.5:
                            R[i]=[a+b[1:],A[1],False];del R[j];go=True
                    if go:break
                if go:break
            if go:break
    ech=[]
    for c,w,z in R:
        q=c[0][1];L=[q]
        for s in c[1:]:
            if s[0]=='Z':e=('L',c[0][1])
            else:e=s
            n=1 if e[0]=='L' else 60;L+=[_bez(q,e,(i+1)/n) for i in range(n)];q=e[-1]
        ech.append(L)
    def dist(p,L):
        m=1e9
        for a,b in zip(L,L[1:]):
            dx,dy=b[0]-a[0],b[1]-a[1];l=dx*dx+dy*dy;t=0 if not l else max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/l))
            m=min(m,hy(p,(a[0]+dx*t,a[1]+dy*t)))
        return m
    o=[]
    for i,(c,w,z) in enumerate(R):
        if not z:
            for _ in(0,1):
                if len(c)>1 and any(j!=i and R[j][1]>=w-.01 and dist(c[0][1],ech[j])<eps for j in range(len(R))):c=_rogne(c,.12*w)
                c=_rev(c)
        o.append((c,w))
    return o
def outline(ps,ox,SW=5,ch=''):
    I=ITA
    if ITA and ch and ch in DROITS:I=0;ox+=dcl(ch)
    X=lambda q:((q[0]+ox-(q[1]+15)*I)*K,(2.5-q[1])*K)
    tot=None;_rec=[]
    for c in ps:
        _rec.append(([(q[0],)+tuple(X(t) for t in q[1:]) for q in c],None))
        _w=SW*(mix(1,.76,.62) if ch and ch in 'ÅåŮů' and c is ps[-1] else mix(1,1,.78) if ch and ch in 'ŐőŰű' and any(c is q for q in ps[-2:]) else mix(1,1,.74) if ch and ch in 'ñãõÑÃÕĩũĨŨøØ' and c is ps[-1] else 1)*K;_rec[-1]=(_rec[-1][0],_w)
    for c,_w in jonctions(_rec):
        p=mk()
        for q in c:{'M':mv,'L':ln,'C':cv}[q[0]](p,None,*[v for t in q[1:] for v in t]) if q[0]!='Z' else cl(p)
        o=norm(stroke(p,None,_w,1,1,4),False)
        tot=o if tot is None else union(tot,o,False)
    global LAST;LAST=_rec
    cs=[]
    def cb(_,e):
        e=e.contents;n=[1,1,2,3,0][e.t];q=[(e.p[i].x,e.p[i].y) for i in range(n)]
        if e.t==0:cs.append([('M',q[0])])
        elif e.t<4:cs[-1].append(('LQC'[e.t-1],*q))
    app(tot,None,CB(cb))
    out=[]
    for c in cs:
        cur=c[0][1];pts=[(cur,1)]
        for s in c[1:]:
            if s[0]=='L':pts.append((s[1],1))
            elif s[0]=='Q':pts+=[(s[1],0),(s[2],1)]
            else:
                a,b,e=s[1:]
                err=max(abs(e[k]-3*b[k]+3*a[k]-cur[k]) for k in(0,1))
                n=max(1,int((err/20.8/.3)**(1/3)+.999))
                pt=lambda t:tuple((1-t)**3*cur[k]+3*(1-t)**2*t*a[k]+3*(1-t)*t*t*b[k]+t**3*e[k] for k in(0,1))
                dv=lambda t:tuple(3*(1-t)**2*(a[k]-cur[k])+6*(1-t)*t*(b[k]-a[k])+3*t*t*(e[k]-b[k]) for k in(0,1))
                for i in range(n):
                    t0,t1=i/n,(i+1)/n;h=t1-t0;p0,p1,d0,d1=pt(t0),pt(t1),dv(t0),dv(t1)
                    pts+=[(tuple((p0[k]+p1[k])/2+h*(d0[k]-d1[k])/4 for k in(0,1)),0),(p1,1)]
            cur=s[-1]
        r=[]
        for q,on in pts:
            q=(round(q[0]),round(q[1]),on)
            if not r or q[:2]!=r[-1][:2]:r.append(q)
            elif on:r[-1]=q # deux points au meme endroit : garder celui qui est sur la courbe
        while len(r)>1 and r[0][:2]==r[-1][:2]:
            z=r.pop()
            if z[2]:r[0]=z
        # un point pose au milieu de ses deux poignees est sous-entendu en TrueType : sans lui la courbe est parfaitement lisse
        r=[t for i,t in enumerate(r) if not(t[2] and not r[i-1][2] and not r[(i+1)%len(r)][2] and all(abs((r[i-1][k]+r[(i+1)%len(r)][k])/2-t[k])<=.5 for k in(0,1)))]
        ar=sum(r[i-1][0]*r[i][1]-r[i][0]*r[i-1][1] for i in range(len(r)))/2
        if abs(ar)>60:out.append((ar,r))
    if max(out,key=lambda t:abs(t[0]))[0]>0:out=[(-a,r[::-1]) for a,r in out]
    return [r for _,r in out]
# --- approches (axe du trait), d'apres le dessin de depart
sb={}
def st(chars,l,r):
    for c in chars:sb[c]=(l,r)
st('HIMN',6,6);st('BDR',6,4.5);st('P',6,3.5);st('EFL',6,3.5);st('K',6,3);st('U',5.8,5.8);st('OQ',4.8,4.8);st('CG',4.8,4.2);sb['G']=(4.8,5.8)
st('S',4.5,4.5);st('AVWXY',3.9,3.9);st('T',3.6,3.6);st('Z',4,4);st('J',3.5,6)
st('adgquj',4.5,5);st('bp',5,4.5);st('hnmi',5,5);st('oe',4.4,4.4);st('c',4.4,3.5);st('s',4,4);st('l',5,3);st('k',5,3);st('r',5,3.6);st('ft',3.5,3.5);st('vwxy',3.8,3.8);sb['y']=(5,5);st('z',3.8,3.8);st('j',3,5)
st('0235689$€§',4.5,4.5);st('1',4,6);st('4',3.5,3.5);st('7',3.5,3.5);st('¥',3,3);st('/',3,3);st("!':",5.5,5.5);st('.,',4,4.5);st('?',4,4);st('-',4.5,4.5)
sb.update({'i':(6.8,6.8),'l':(6.8,5.4),'f':(3.5,5),'j':(.75,5)})
sb['1']=(5.5,8)
import unicodedata
sb.update(SIG)
def bearing(c):
    if c in BRG:return BRG[c][0]+EX,BRG[c][1]+EX
    b=unicodedata.normalize('NFD',c)[0]
    if b=='i' and c!='i':return None
    return sb[b][0]+EX,sb[b][1]+EX
glyphs=[];cmap={};names=[]
LAST=[];DUMP=[]
def add(n,cs,adv):
    global LAST
    DUMP.append((n,LAST,round(adv)));LAST=[]
    return add0(n,cs,adv)
def add0(n,cs,adv):glyphs.append((cs,round(adv)));names.append(n);return len(glyphs)-1
W0=[(80,0,1),(80,720,1),(480,720,1),(480,0,1)];W1=[(140,60,1),(420,60,1),(420,660,1),(140,660,1)]
add('.notdef',[W0,W1],560)
ESP,FINE=12.5,7
i=add('space',[],ESP*K)
for u in(0x20,0xA0):cmap[u]=i
cmap[0x202F]=add('uni202F',[],FINE*K)
gid={}
for c in sorted(G):
    ps=G[c][0];w=bb(ps)[2];b=bearing(c)
    if c in 'îïíìĩīĭ':l=r=3.6+EX
    elif c in 'ÎÏÍÌĨĪĬ':l=r=4+EX
    else:
        l,r=b;base=unicodedata.normalize('NFD',c)[0]
        # un accent ne doit pas elargir la lettre
    gid[c]=add('uni%04X'%ord(c),outline(ps,l,ep(c),VB.get(c,c)),(w+l+r)*K);cmap[ord(c)]=gid[c]
# accents combinants : chasse nulle, dessines sur la lettre precedente
for _u,_a in zip((0x300,0x301,0x302,0x303,0x304,0x306,0x307,0x308,0x30A,0x30B,0x30C),'`´^~¯˘˙¨˚˝ˇ'):cmap[_u]=add('uni%04X'%_u,outline(tr(parse(acc[_a]),dy=-40.5-(1.8*FB if _a!='˚' else 0)),-16,ep({'^':'ˆ','~':'˜'}.get(_a,_a)) if _a!='`' else SW),0)
for _u,_d in((0x326,parse(_vb)),(0x327,tr(G['¸'][0],dx=-bb(G['¸'][0])[2]/2)),(0x328,parse(_og))):cmap[_u]=add('uni%04X'%_u,outline(tr(_d,dy=1.7*FB if _u==0x326 else 0),-16 if _u!=0x328 else -11,SW),0)
for _a,_b in((0x3A9,0x2126),(0x394,0x2206),(0xB5,0x3BC),(0x2D,0xAD)):
    for q,r in((_a,_b),(_b,_a)):
        if q in cmap and r not in cmap:cmap[r]=cmap[q]
cmap[0x2019]=gid['’' if '’' in gid else "'"];cmap[0x2BC]=cmap[0x2019];cmap[0x2010]=cmap[0x2011]=gid['-']
# chiffres de meme largeur, option OpenType tnum (les autres ont deja cette largeur)
TN={}
for c,_d in(('1',-1),('4',0),('7',0),(OS['0'],0),(OS['1'],-1),(OS['2'],0),(OS['4'],0),(OS['7'],0)):
    ps=G[c][0];w=bb(ps)[2];_w=(37-w)/2;l,r=_w+_d+EX,_w-_d+EX
    TN[gid[c]]=add('uni%04X.tnum'%ord(c),outline(ps,l,ep(c)),(w+l+r)*K)
kern={(TN[gid['1']],TN[gid['1']]):round(-8*K),(TN[gid[OS['1']]],TN[gid[OS['1']]]):round(-8*K)}
def kp(L,R,v):
    for a in L:
        for b in R:kern[gid[a],gid[b]]=round(v*K)
kp('T','acdegoqs',-6);kp('T','mnpruvwxyz',-4.5);kp('TVWY','.,',-7);kp('P','.,',-8);kp('F','.,',-7)
kp('VY','acdegoqs',-3.5);kp('W','acdegoqs',-1.5);kp('AÀÂ','TVY',-4.5);kp('TVY','AÀÂ',-4.5);kp('A','W',-2);kp('W','A',-2);kp('L','TVY',-6);kp('L',"'",-6)
kp('PF','AÀÂ',-4);kp('r','.,',-4);kp('vwy','.,',-3);kp('A',"'",-3);kp('KX','OCGQ',-2);kp('T','éèêë',-3)
kp('T','òõãñ',-3);kp('Ã','TVY',-4.5);kp('TVY','Ã',-4.5);kp('PF','Ã',-4);kp('KX','ÒÕ',-2)
if 'ö' in gid:kp('T','óöá',-3);kp('Á','TVY',-4.5);kp('TVY','Á',-4.5);kp('PF','Á',-4);kp('KX','ÓÖ',-2)
if NV8:
    nb=lambda s:[c for c in NV8 if c in 'ðøþłđħŧ' and {'ø':'o','ð':'o'}.get(c,'') in s and c in 'øð' or len(unicodedata.normalize('NFD',c))==2 and unicodedata.normalize('NFD',c)[0] in s]
    kp('T',nb('aceosg'),-3);kp('VY',nb('aceosg'),-2);kp('PF',nb('A'),-4);kp('TVY',nb('A'),-4.5);kp(nb('A'),'TVY',-4.5);kp(nb('T'),'aceo',-4);kp(nb('Y'),'aceo',-3);kp(['Ĺ','Ļ','Ł'],'TVY',-6);kp(['ď','ľ'],'aeouáéóú',-3.5);kp('ť','aeouáéóú',-1.5)
if '’' in gid:kp('L','’',-6);kp('A','’',-3)
if 'œ' in gid:kp('T','œæ',-6);kp('VY','œæ',-3.5);kp('W','œæ',-1.5);kp('L','”',-6)
NP=set()
if 1: # lettres accentuees : meme reglage que la lettre simple
    _sp={'ø':'o','Ø':'O','ł':'l','Ł':'L'}
    def _bs(c):
        d=unicodedata.normalize('NFD',c);return _sp.get(c) or (d[0] if len(d)==2 else None)
    _var={}
    for c in gid:
        if _bs(c):_var.setdefault(_bs(c),[]).append(c)
    _rev={g:c for c,g in gid.items()}
    for (a,b),v in list(kern.items()):
        a,b=_rev.get(a),_rev.get(b)
        if not a or not b or _bs(a) or _bs(b):continue
        for x in [a]+[q for q in _var.get(a,[]) if q not in 'ďťľ']:
            for y in [b]+_var.get(b,[]):
                if (x,y)==(a,b):continue
                w=v
                if a=='T' and y!=b and y.islower() and unicodedata.normalize('NFD',y)[-1] not in '\u0327\u0328\u0326' and y!='ø':w=max(v,-3*K)
                k=(gid[x],gid[y])
                if kern.get(k,0)>w:kern[k]=w;NP.add(k)
# la variante du a suit les reglages du a
_vg={gid[c]:gid[v] for c,v in VA.items()}
for (a,b),v in list(kern.items()):
    for x in{a,_vg.get(a,a)}:
        for y in{b,_vg.get(b,b)}:
            if (x,y)!=(a,b):
                kern[x,y]=v
                if (a,b) in NP:NP.add((x,y))
# --- controle : aucune paire ne doit avoir moins de 1.6 d'air (trait = 5)
import string
off={c:(3.6+EX if c in 'îïíìĩīĭ' else 4+EX if c in 'ÎÏÍÌĨĪĬ' else bearing(c)[0]) for c in gid}
def dense(ps):
    o=[]
    for c in ps:
        q=pts([c]);
        if c[-1][0]=='Z':q.append(q[0])
        for a,b in zip(q,q[1:]):
            n=max(1,int(max(abs(a[0]-b[0]),abs(a[1]-b[1]))))
            o+=[(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for i in range(n+1)]
    return o
DN={c:dense(G[c][0]) for c in gid}
def bord(q,s):
    d={}
    for x,y in q:
        k=round(y*4)
        if k not in d or s*x>s*d[k][0]:d[k]=(x,y)
    return list(d.values())
DR={c:bord([q for q in DN[c] if q[0]>bb(G[c][0])[2]-20],1) for c in gid};DL={c:bord([q for q in DN[c] if q[0]<20],-1) for c in gid}
if ITA:
    for d in(DR,DL):
        for c in d:
            d[c]=[(x+dcl(c),y) for x,y in d[c]] if c in DROITS else [(x-(y+15)*ITA,y) for x,y in d[c]]
lo=[c for c in gid if c.islower()];up=[c for c in gid if c.isupper()];dg=list(string.digits);pu=list(".,:!?-'")+[c for c in '«»();"“”–—…%+=&@°£×„‚‘’*#[]'+globals().get('SYM','') if c in gid]
fix=[];MG=SW+1.6
for A,Bq in[(lo,lo+pu),(up,up+lo+pu),(dg,dg+pu),(list(OS.values()),list(OS.values())+pu+lo),(list(VB),lo+pu+list(VB)+list(OS.values())),(lo+up+list(OS.values())+[c for c in "'«(“\"–—…%+=&@°£×„‚‘’*#["+SYM if c in gid],list(VB)),(lo+up+[c for c in "'«(“\"–—…%+=&@°£×„‚‘’*#["+SYM if c in gid],list(OS.values())),([c for c in "'«(“\"–—…%+=&@°£×„‚‘’*#["+globals().get('SYM','') if c in gid],lo+up+dg)]:
    for a in A:
        R=DR[a]
        for b in Bq:
            k=(gid[a],gid[b]);dx=glyphs[k[0]][1]/K-off[a]+off[b]+kern.get(k,0)/K
            L=DL[b]
            need=0;MG=SW+(2.6 if k in NP else 1.6)
            if not R or not L or min(u for u,_ in L)+dx-max(x for x,_ in R)>=MG:continue # trop loin pour se toucher
            for x,y in R:
                for u,v in L:
                    dy=abs(v-y)
                    if dy<MG:need=max(need,(MG**2-dy*dy)**.5-(u+dx-x))
            if need>.05:kern[k]=kern.get(k,0)+round(need*K+.5);fix.append((a+b,round(need,1)))
NA=len(NP);print('nouvelles',NA)
for k in NP:
    if kern[k]>0:kern[k]=0
print('paires ecartees',len(fix),sorted(fix,key=lambda t:-t[1])[:40])
# --- interlettrage : +30 millieme(s), +15 en fin ; dessins et paires inchanges
AG,AD={2:(7,8),3.5:(11,11)}.get(SW,(15,15)) # gauche, droite
def _air(i,cs,adv,mv): # -> decalage du dessin, nouvelle chasse
    n=names[i]
    if n=='.notdef':return 0,adv
    if n=='space':return 0,adv # espace de 12,5, choisi avec les lettres desserrees
    if n=='uni202F':return 0,adv-AG-AD # espace fine : blanc visible inchange
    if n=='uni%04X'%ord(FB_):return -AD,adv-AG-AD # barre de fraction : assemblage inchange
    if adv==0:return -AD,0 # accents combinants : restent centres sur la lettre
    return AG,adv+AG+AD
for i,(cs,adv) in enumerate(glyphs):
    d,a=_air(i,cs,adv,0);glyphs[i]=([[(x+d,y,on) for x,y,on in c] for c in cs],a)
for i,(n_,ps_,adv) in enumerate(DUMP):
    d,a=_air(i,0,adv,0);DUMP[i]=(n_,[([(s[0],)+tuple((x+d,y) for x,y in s[1:]) for s in c],w) for c,w in ps_],a)
# --- tables
p=struct.pack
glyf=b'';loca=[0];hm=b'';boxes=[];mp=mc=0
for cs,adv in glyphs:
    if cs:
        q=[t for c in cs for t in c];mp=max(mp,len(q));mc=max(mc,len(cs))
        x0,y0,x1,y1=min(t[0] for t in q),min(t[1] for t in q),max(t[0] for t in q),max(t[1] for t in q)
        e=-1;d=p('>5h',len(cs),x0,y0,x1,y1)
        for c in cs:e+=len(c);d+=p('>H',e)
        d+=p('>H',0)+bytes(t[2] for t in q)
        for k in(0,1):
            v=0
            for t in q:d+=p('>h',t[k]-v);v=t[k]
        d+=b'\0'*(-len(d)%4);glyf+=d
    else:x0=y0=x1=y1=0
    boxes.append((x0,y0,x1,y1,adv,bool(cs)));hm+=p('>Hh',adv,x0);loca.append(len(glyf))
B=[b for b in boxes if b[5]];n=len(glyphs)
xm,ym,xM,yM=min(b[0] for b in B),min(b[1] for b in B),max(b[2] for b in B),max(b[3] for b in B)
ASC,DESC=990,-300;WA,WD=max(990,yM),max(300,-ym)
STY,WGT,FSS,MAC={2:('Light',300,0x40,0),5:('Regular',400,0x40,0),7:('Bold',700,0x20,1),3.5:('SemiLight',350,0x40,0),6:('Medium',500,0x40,0)}[SW]
if ITA:FSS=FSS&~0x40|1;MAC|=2
now=int(time.time())+2082844800
T={}
T[b'head']=p('>IIIIHHqqhhhhHHhhh',0x10000,round(1.033*65536),0,0x5F0F3CF5,3,1000,now,now,xm,ym,xM,yM,MAC,8,2,1,0)
T[b'hhea']=p('>IhhhHhhhhhhhhhhhH',0x10000,ASC,DESC,0,max(b[4] for b in B),xm,min(b[4]-b[2] for b in B),xM,*((1000,round(1000*ITA)) if ITA else (1,0)),0,0,0,0,0,0,n)
T[b'maxp']=p('>I14H',0x10000,n,mp,mc,0,0,2,0,0,0,0,0,0,0,0)
T[b'hmtx']=hm;T[b'glyf']=glyf;T[b'loca']=p('>%dI'%(n+1),*loca)
us=sorted(cmap);segs=[]
for u in us:
    if segs and u==segs[-1][1]+1 and cmap[u]-u==segs[-1][2]:segs[-1][1]=u
    else:segs.append([u,u,cmap[u]-u])
segs.append([0xFFFF,0xFFFF,1]);sc=len(segs);es=len(bin(sc))-3;sr=2*2**es
sub=p('>4H',sc*2,sr,es,sc*2-sr)+b''.join(p('>H',s[1]) for s in segs)+p('>H',0)+b''.join(p('>H',s[0]) for s in segs)+b''.join(p('>H',s[2]&0xFFFF) for s in segs)+p('>%dH'%sc,*[0]*sc)
sub=p('>3H',4,len(sub)+6,0)+sub
T[b'cmap']=p('>HHHHIHHI',0,2,0,3,20,3,1,20)+sub
FAM='Brusseleir';_it=bool(ITA)
_sty={('Regular',True):'Italic'}.get((STY,_it),STY+(' Italic' if _it else ''));PS='Brusseleir-'+_sty.replace(' ','')
_n2=('Bold' if STY=='Bold' else '')+(' Italic' if _it else '');_n2=_n2.strip() or 'Regular'
nm=[(0,'Copyright © 2026 Carl Lambert'),(1,FAM+(' '+STY if STY not in('Regular','Bold') else '')),(2,_n2),(3,'1.033;'+PS),(4,FAM+('' if _sty=='Regular' else ' '+_sty)),(5,'Version 1.033'),(6,PS),(9,'Carl Lambert'),(13,'This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at: https://openfontlicense.org'),(14,'https://openfontlicense.org')]+([(16,FAM),(17,_sty)] if STY not in('Regular','Bold') else []);rec=b'';dat=b''
for i,s in nm:s=s.encode('utf-16-be');rec+=p('>6H',3,1,0x409,i,len(s),len(dat));dat+=s
T[b'name']=p('>3H',0,len(nm),6+len(rec))+rec+dat
aw=round(sum(b[4] for b in boxes if b[4])/len(boxes))
T[b'OS/2']=p('>HhHHH11h10s4I4sHHHhhhHHIIhhHHH',4,aw,WGT,5,0,650,600,0,75,650,600,0,350,50,280,0,bytes(10),0xA0000067,0x6E,0,0,b'NONE',FSS,us[0],us[-1],ASC,DESC,0,WA,WD,0x93,0,560,720,0,32,2)
ns=b''.join(bytes([len(s)])+s.encode() for s in names)
T[b'post']=p('>IIhhIIIII',0x20000,(-10<<16)&0xFFFFFFFF if ITA else 0,-120,50,0,0,0,0,0)+p('>H',n)+b''.join(p('>H',258+i) for i in range(n))+ns
kk=sorted(kern);m=len(kk);es=len(bin(m))-3;sr=6*2**es
_k=sorted(TN);_n=len(_k)
_st=p('>HHH',2,6+2*_n,_n)+b''.join(p('>H',TN[g]) for g in _k)+p('>HH',1,_n)+b''.join(p('>H',g) for g in _k)
_ok=sorted((gid[d],gid[o]) for d,o in OS.items())
_on=p('>HHH',2,6+2*len(_ok),len(_ok))+b''.join(p('>H',b) for _,b in _ok)+p('>HH',1,len(_ok))+b''.join(p('>H',a) for a,_ in _ok)
def _lig(l): # [(lettres, glyphe)] -> LigatureSubst format 1
    d={}
    for q,c in l:d.setdefault(gid[q[0]],[]).append((gid[q[1]],gid[c]))
    ks=sorted(d);cv=p('>HH',1,len(ks))+b''.join(p('>H',k) for k in ks);sets=[]
    for k in ks:
        m=d[k];sets.append(p('>H',len(m))+b''.join(p('>H',2+2*len(m)+6*i) for i in range(len(m)))+b''.join(p('>HHH',c,2,b) for b,c in m))
    h=6+2*len(ks);o=h+len(cv);r=p('>HHH',1,h,len(ks))
    for s in sets:r+=p('>H',o);o+=len(s)
    return r+cv+b''.join(sets)
# toutes ces options sont eteintes par defaut
_ft=[(b'dlig',4,_lig([('IJ','Ĳ'),('ij','ĳ')])),(b'onum',1,_on),(b'ss01',4,_lig([('ff',_FF),('fi',_FI),('fl',_FL),('tt',_TT)])),
 (b'ss02',4,_lig([('ch',_CH),('ck',_CK),('st',_ST)])),(b'tnum',1,_st)]
def _sg(d): # {glyphe:glyphe} -> SingleSubst format 2
    k=sorted(d);return p('>HHH',2,6+2*len(k),len(k))+b''.join(p('>H',d[g]) for g in k)+p('>HH',1,len(k))+b''.join(p('>H',g) for g in k)
def _ch(bt,la,inp,ix): # contexte enchaine format 3 : un seul glyphe remplace
    cs=[] if not bt else bt if isinstance(bt,list) else [bt];o=2+2+2*len(cs)+4+2+2*len(la)+2+(4 if ix is not None else 0);t=b'';of=[]
    for g in cs+[inp]+la:g=sorted(g);of.append(o+len(t));t+=p('>HH',1,len(g))+b''.join(p('>H',q) for q in g)
    a=len(cs);return p('>HH',3,a)+b''.join(p('>H',q) for q in of[:a])+p('>HH',1,of[a])+p('>H',len(la))+b''.join(p('>H',q) for q in of[a+1:])+(p('>HHH',1,0,ix) if ix is not None else p('>H',0))+t # ix None : contexte a laisser intact
_D={gid[d] for d in NU};_N={gid[v] for v in NU.values()};_E={gid[v] for v in DE.values()};_S={gid['/'],gid['⁄']};_F={gid[FB_]}
# d'abord les fractions, puis les autres options
# une date (12/05/2024) n'est pas une fraction
_dt=[_ch([_S],[],_D,None),_ch([_D,_S],[],_D,None)]+[_ch(None,[_D]*k+[_S]+[_D]*j+[_S,_D],_D,None) for k in(3,2,1,0) for j in(1,2)]
_LK=[(6,_dt+[_ch(None,[_D]*k+[_S,_D],_D,3) for k in(3,2,1,0)]),(6,[_ch(_N,[_D],_S,5)]),(6,[_ch(_F|_E,[],_D,4)]),
 (1,[_sg({gid[d]:gid[v] for d,v in NU.items()})]),(1,[_sg({gid[d]:gid[v] for d,v in DE.items()})]),(1,[_sg({g:gid[FB_] for g in _S})])]
_fe=[(b'frac',[0,1,2])]
for _t,_y,_d in _ft+[(b'ss03',1,_sg(_vg))]:_fe.append((_t,[len(_LK)]));_LK.append((_y,[_d]))
_fe.sort();_m=len(_fe)
_sl=p('>H',2)+b'DFLT'+p('>H',14)+b'latn'+p('>H',14)+p('>HH',4,0)+p('>HHH',0,0xFFFF,_m)+b''.join(p('>H',i) for i in range(_m))
_fl=p('>H',_m);_o=2+6*_m;_fb=b''
for _t,_ix in _fe:_fl+=_t+p('>H',_o+len(_fb));_fb+=p('>HH',0,len(_ix))+b''.join(p('>H',i) for i in _ix)
_fl+=_fb;_ll=p('>H',len(_LK));_o=2+2*len(_LK);_lb=b''
for _t,_ss in _LK:
    _ll+=p('>H',_o+len(_lb));_q=6+2*len(_ss);_x=p('>HHH',_t,0,len(_ss))
    for _z in _ss:_x+=p('>H',_q);_q+=len(_z)
    _lb+=_x+b''.join(_ss)
_ll+=_lb
T[b'GSUB']=p('>IHHH',0x10000,10,10+len(_sl),10+len(_sl)+len(_fl))+_sl+_fl+_ll
T[b'kern']=p('>HHHHH4H',0,1,0,14+6*m,1,m,sr,es,6*m-sr)+b''.join(p('>HHh',a,b,kern[a,b]) for a,b in kk)
# les memes paires au format moderne : GPOS, PairPos format 1, option kern (active par defaut)
_g={}
for (a,b),v in kern.items():
    if v:_g.setdefault(a,[]).append((b,v))
_ks=sorted(_g);_h=10+2*len(_ks);_cv=p('>HH',1,len(_ks))+b''.join(p('>H',k) for k in _ks);_pp=p('>HHHHH',1,_h,4,0,len(_ks));_ps=b'';_o=_h+len(_cv)
for k in _ks:_pp+=p('>H',_o+len(_ps));_ps+=p('>H',len(_g[k]))+b''.join(p('>Hh',b,v) for b,v in sorted(_g[k]))
_pp+=_cv+_ps
_sl=p('>H',2)+b'DFLT'+p('>H',14)+b'latn'+p('>H',14)+p('>HH',4,0)+p('>HHHH',0,0xFFFF,1,0)
_fl=p('>H',1)+b'kern'+p('>H',8)+p('>HHH',0,1,0)
_ll=p('>HH',1,4)+p('>HHHH',2,0,1,8)+_pp
T[b'GPOS']=p('>IHHH',0x10000,10,10+len(_sl),10+len(_sl)+len(_fl))+_sl+_fl+_ll
T[b'gasp']=p('>4H',1,1,0xFFFF,15) # lissage a toutes les tailles sous Windows
def ck(d):d+=b'\0'*(-len(d)%4);return sum(struct.unpack('>%dI'%(len(d)//4),d))&0xFFFFFFFF
tg=sorted(T);m=len(tg);es=len(bin(m))-3;sr=16*2**es
hd=p('>IHHHH',0x10000,m,sr,es,16*m-sr);off=12+16*m;body=b''
for t in tg:
    d=T[t];hd+=t+p('>III',ck(d),off+len(body),len(d));body+=d+b'\0'*(-len(d)%4)
f=bytearray(hd+body);adj=(0xB1B0AFBA-ck(bytes(f)))&0xFFFFFFFF
h=off+sum((len(T[t])+3)//4*4 for t in tg if t<b'head');f[h+8:h+12]=p('>I',adj)
open(DST+'/'+PS+'.ttf','wb').write(f)
print(n,'glyphes',len(f),'octets; max points',mp,'bbox',xm,ym,xM,yM,'paires',len(kern))
print({c:len(glyphs[gid[c]][0]) for c in 'AOBoegit468ÉçSx$€§'})

import json;json.dump({c:len(glyphs[gid[c]][0]) for c in gid},open(DST+'/contours.json','w'))

import pickle;pickle.dump((DUMP,dict(kern)),open(DST+'/d.pk','wb'))
