import sys,pickle,struct,math
S,OUT=sys.argv[1:3];IT=len(sys.argv)>3;SRC='vi' if IT else 'vf';p=struct.pack;U=struct.unpack
M=[pickle.load(open(f'{S}/{SRC}/{w}/d.pk','rb')) for w in '257'];DU=[m[0] for m in M];KE=[m[1] for m in M]
sub=lambda a,b:(a[0]-b[0],a[1]-b[1]);cr=lambda a,b:a[0]*b[1]-a[1]*b[0];dt=lambda a,b:a[0]*b[0]+a[1]*b[1]
ln=lambda a:math.hypot(*a);un=lambda a:(a[0]/ln(a),a[1]/ln(a))
add=lambda a,b,k=1:(a[0]+b[0]*k,a[1]+b[1]*k)
def segs(path): # -> segments ('L'|'C', points), ferme
    o=[];cur=st=None;z=False
    for s in path:
        if s[0]=='M':cur=st=s[1]
        elif s[0]=='Z':
            z=True;o.append(('L',[cur,st]));cur=st
        else:o.append((s[0],[cur]+list(s[1:])));cur=s[-1]
    return o,z
def bez(q,t):
    a,b,c,d=q;m=1-t
    P=tuple(m**3*a[k]+3*m*m*t*b[k]+3*m*t*t*c[k]+t**3*d[k] for k in(0,1))
    D=tuple(3*m*m*(b[k]-a[k])+6*m*t*(c[k]-b[k])+3*t*t*(d[k]-c[k]) for k in(0,1))
    E=tuple(6*m*(c[k]-2*b[k]+a[k])+6*t*(d[k]-2*c[k]+b[k]) for k in(0,1))
    return P,D,E
def ends(s): # tangentes de debut et de fin
    if s[0]=='L':t=un(sub(s[1][1],s[1][0]));return t,t
    q=s[1];a=next(x for x in q[1:] if ln(sub(x,q[0]))>.01);b=next(x for x in q[2::-1] if ln(sub(x,q[3]))>.01)
    return un(sub(a,q[0])),un(sub(q[3],b))
def side(s,h,n): # decalage a gauche de h : points quadratiques apres le premier
    if s[0]=='L':
        t=ends(s)[0];N=(-t[1],t[0]);return add(s[1][0],N,h),[(add(s[1][1],N,h),1)]
    P=[];ta,tb=ends(s)
    for i in range(n+1):
        t=i/n;B,D,E=bez(s[1],t)
        T=ta if i==0 else tb if i==n else un(D);N=(-T[1],T[0]);L=ln(D)
        if L<1e-3:t2=min(max(t,1e-3),1-1e-3);_,D,E=bez(s[1],t2);L=ln(D)
        k=cr(D,E)/L**3;f=1-h*k;P.append((add(B,N,h),(D[0]*f,D[1]*f),T,f))
    o=[]
    for (a,da,ta,fa),(b,db,tb,fb) in zip(P,P[1:]):
        c=tuple((a[k]+b[k])/2+(da[k]-db[k])/4/n for k in(0,1));x=cr(ta,tb);v=sub(b,a)
        if abs(x)>.03 and dt(ta,tb)>-.3 and fa>0 and fb>0: # controle au croisement des tangentes : raccord lisse
            u=cr(v,tb)/x;w=cr(v,ta)/x
            if u>0 and w<0 or u>0 and w>0 and dt(sub(b,add(a,ta,u)),tb)>0:c=add(a,ta,u)
        o+=[(c,0),(b,1)]
    return P[0][0],o
def arc(c,v,ang,m): # arc depuis c+v, m quadratiques ; sans le point de depart
    o=[]
    for i in range(m):
        a=ang*(i+.5)/m;r=1/math.cos(ang/m/2);b=ang*(i+1)/m
        rot=lambda g,k=1:(c[0]+k*(v[0]*math.cos(g)-v[1]*math.sin(g)),c[1]+k*(v[0]*math.sin(g)+v[1]*math.cos(g)))
        o+=[(rot(a,r),0),(rot(b),1)]
    return o
def rev(s):return (s[0],s[1][::-1])
def turn(a,b):return math.degrees(math.atan2(cr(a,b),dt(a,b)))
def tour(ss,h,J,NN,closed): # un cote complet, joints compris
    st,o=side(ss[0],h,NN[0]);res=[(st,1)]+o;n=len(ss)
    for i in range(1,n+(1 if closed else 0)):
        j=J[i%n];a=ends(ss[i-1])[1];s=ss[i%n];b=ends(s)[0];c=s[1][0];st,o=side(s,h,NN[i%n])
        if j=='droit':pass # joint lisse
        elif j=='ext':res+=arc(c,(-a[1]*h,a[0]*h),-math.radians(abs(turn(a,b))),4)
        else:res+=[(c,1),(st,1)]
        if i<n:res+=o
    if closed:res.pop() # dernier point = premier
    return res
def virage(s): # angle total parcouru par la courbe
    T=[ends(s)[0]]+[un(bez(s[1],i/16)[1]) for i in range(1,16) if ln(bez(s[1],i/16)[1])>1e-3]+[ends(s)[1]]
    return sum(abs(turn(a,b)) for a,b in zip(T,T[1:]))
def glyph(recs): # recs : 3 listes de (chemin,epaisseur) -> 3 listes de contours
    out=[[],[],[]]
    for tri in zip(*recs):
        X=[segs(q[0]) for q in tri];z=X[0][1];n=len(X[0][0])
        keep=[i for i in range(n) if any(max(ln(sub(a,x[0][i][1][0])) for a in x[0][i][1][1:])>.05 for x in X)]
        SS=[[x[0][i] for i in keep] for x in X];n=len(keep)
        NN=[2 if s[0]=='L' else max(max(2,math.ceil((max(abs(q[k][1][3][e]-3*q[k][1][2][e]+3*q[k][1][1][e]-q[k][1][0][e]) for e in(0,1) for q in SS)/20.8/.3)**(1/3))) for _ in(0,)) for k,s in enumerate(SS[0])]
        NN=[a if s[0]=='L' else max(a,max(math.ceil(virage(q[k])/22) for q in SS)) for k,(a,s) in enumerate(zip(NN,SS[0]))]
        J=[]
        for i in range(n):
            t=[turn(ends(q[i-1])[1],ends(q[i])[0]) for q in SS];J.append(t)
        def jt(t,left):
            if max(map(abs,t))<2.5:return 'droit'
            assert min(t)*max(t)>0,('angle change de sens',t)
            return 'int' if (t[0]>0)==left else 'ext'
        for m,(q,(_,w)) in enumerate(zip(SS,tri)):
            h=w/2;R=[rev(s) for s in q[::-1]]
            JL=[jt(t,True) for t in J];JR=[None]*n
            for i in range(n):JR[(n-i)%n]=jt([-x for x in J[i]],True)
            if z:out[m]+=[tour(q,h,JL,NN,True),tour(R,h,JR,NN[::-1],True)]
            else:
                a=tour(q,h,JL,NN,False);b=tour(R,h,JR,NN[::-1],False)
                e=q[-1][1][-1];t=ends(q[-1])[1];s0=q[0][1][0];t0=ends(q[0])[0]
                c=a+arc(e,(-t[1]*h,t[0]*h),-math.pi,4)[:-1]+b+arc(s0,(t0[1]*h,-t0[0]*h),-math.pi,4)[:-1];out[m].append(c)
    # sens des contours : exterieur horaire (trait a gauche = positif)
    return [[[ (round(x),round(y),on) for (x,y),on in c] for c in g] for g in out]
G=[]
for a,b,c in zip(*DU):
    r=[list(x[1]) for x in(a,b,c)]
    if a[0]=='uni00E6':
        l=r[0][0][0];v=sub(l[-1][1],l[-2][-1])
        for k in(1,2):q,w=r[k][0];r[k][0]=(q+[('L',add(q[-1][-1],v))],w)
    if a[0]=='uni2022':r=[[(x[-1][0],2*R*16)] for x,R in zip(r,(3.6,5.1,7.1))]
    G.append((a[0],glyph(r) if r[0] else [[],[],[]],[x[2] for x in(a,b,c)]))
for n,g,_ in G:assert len({str([[q[2] for q in c] for c in m]) for m in g})==1,n
# --- fichier de base : tables du normal
d=open(f'{S}/r/Brusseleir-Italic.ttf' if IT else f'{S}/r/Brusseleir-Regular.ttf','rb').read();T={t:d[o:o+l] for t,_,o,l in(U('>4sIII',d[12+16*i:28+16*i]) for i in range(U('>H',d[4:6])[0]))}
N0=[[(80,0,1),(80,720,1),(480,720,1),(480,0,1)],[(140,60,1),(420,60,1),(420,660,1),(140,660,1)]];G[0]=(G[0][0],[N0]*3,G[0][2])
glyf=b'';loca=[0];hm=b'';BX=[];mp=mc=0
for n,g,adv in G:
    cs=g[1]
    if cs:
        q=[t for c in cs for t in c];mp=max(mp,len(q));mc=max(mc,len(cs));xs=[t[0] for t in q];ys=[t[1] for t in q];bx=(min(xs),min(ys),max(xs),max(ys));e=-1;h=p('>5h',len(cs),*bx)
        for c in cs:e+=len(c);h+=p('>H',e)
        h+=p('>H',0)+bytes(t[2]|(0x40 if i==0 else 0) for i,t in enumerate(q))
        for k in(0,1):
            v=0
            for t in q:h+=p('>h',t[k]-v);v=t[k]
        glyf+=h+bytes(-len(h)%4)
    else:bx=(0,0,0,0)
    BX.append(bx);hm+=p('>Hh',adv[1],bx[0]);loca.append(len(glyf))
n=len(G);T[b'glyf']=glyf;T[b'loca']=p(f'>{n+1}I',*loca);T[b'hmtx']=hm;T[b'maxp']=p('>I14H',0x10000,n,mp,mc,0,0,2,0,0,0,0,0,0,0,0)
hd=bytearray(T[b'head']);hd[8:12]=bytes(4);B=[b for b,g in zip(BX,G) if g[1][1]];hd[36:44]=p('>4h',min(b[0] for b in B),min(b[1] for b in B),max(b[2] for b in B),max(b[3] for b in B));T[b'head']=bytes(hd)
# --- gvar
def pd(v):
    o=b'';i=0
    while i<len(v):
        j=i
        if v[i]==0:
            while j<len(v) and v[j]==0 and j-i<64:j+=1
            o+=bytes([0x80|j-i-1])
        elif -128<=v[i]<128:
            while j<len(v) and -128<=v[j]<128 and v[j] and j-i<64:j+=1
            o+=bytes([j-i-1])+p(f'>{j-i}b',*v[i:j])
        else:
            while j<len(v) and not -128<=v[j]<128 and j-i<64:j+=1
            o+=bytes([0x40|j-i-1])+p(f'>{j-i}h',*v[i:j])
        i=j
    return o
data=b'';off=[0]
for _,g,adv in G:
    P=[[t for c in m for t in c] for m in g];h=[];b=b''
    for ti,m in((0,0),(1,2)):
        x=[P[m][i][0]-P[1][i][0] for i in range(len(P[1]))]+[0,adv[m]-adv[1],0,0];y=[P[m][i][1]-P[1][i][1] for i in range(len(P[1]))]+[0]*4
        if any(x) or any(y):s=pd(x)+pd(y);h.append(p('>HH',len(s),ti));b+=s
    if h:r=p('>HH',0x8000|len(h),4+4*len(h))+b''.join(h)+b'\0'+b;data+=r+bytes(-len(r)%4)
    off.append(len(data))
hl=20+4*(n+1);T[b'gvar']=p('>HHHHIHHI',1,0,1,2,hl,n,1,hl+4)+p(f'>{n+1}I',*off)+p('>hh',-16384,16384)+data
# --- espacements variables : GDEF (deltas) + GPOS
keys=sorted(set().union(*KE));items={};ps={}
for a,b in keys:
    v=[k.get((a,b),0) for k in KE];dl=(v[0]-v[1],v[2]-v[1])
    if any(v):ps.setdefault(a,[]).append((b,v[1],items.setdefault(dl,len(items)) if any(dl) else None))
ivd=p('>HHHHH',len(items),2,2,0,1)+b''.join(p('>hh',*k) for k in items)
reg=p('>HH',1,2)+p('>3h',-16384,-16384,0)+p('>3h',0,16384,16384)
ivs=p('>HIHI',1,12,1,12+len(reg))+reg+ivd;T[b'GDEF']=p('>IHHHHHI',0x10003,0,0,0,0,0,18)+ivs
ks=sorted(ps);cov=p('>HH',1,len(ks))+b''.join(p('>H',k) for k in ks);o=10+2*len(ks);tab=p('>HHHHH',1,o,0x44,0,len(ks));sets=b''
for a in ks:
    r=ps[a];base=2+6*len(r);u=sorted({i for *_,i in r if i is not None});tab+=p('>H',o+len(cov)+len(sets))
    sets+=p('>H',len(r))+b''.join(p('>HhH',b,v,0 if i is None else base+6*u.index(i)) for b,v,i in r)+b''.join(p('>HHH',0,i,0x8000) for i in u)
tab+=cov+sets;sl=p('>H',2)+b'DFLT'+p('>H',14)+b'latn'+p('>H',14)+p('>HH',4,0)+p('>HHHH',0,0xFFFF,1,0);fl=p('>H',1)+b'kern'+p('>HHHH',8,0,1,0)
T[b'GPOS']=p('>IHHH',0x10000,10,10+len(sl),10+len(sl)+len(fl))+sl+fl+p('>HHHHHH',1,4,2,0,1,8)+tab
print('GPOS',len(T[b'GPOS']),'reglages variables',len(items),'max points',mp,'contours',mc)
del T[b'kern']
# --- axe, positions nommees, noms
IN=[('Light',300),('SemiLight',350),('Regular',400),('Medium',500),('Bold',700)];fx=lambda v:int(v*65536)
T[b'fvar']=p('>HHHHHHHH',1,0,16,2,1,20,5,8)+b'wght'+p('>iiiHH',fx(300),fx(400),fx(700),0,256)+b''.join(p('>HHi',257+i,0,fx(w)) for i,(_,w) in enumerate(IN))
f2=lambda v:round(v*16384);T[b'avar']=p('>HHHHH',1,0,0,1,4)+p('>8h',f2(-1),f2(-1),0,0,f2(1/3),f2(.5),f2(1),f2(1))
av=b''.join(p('>HHHHi',1,0,2 if w==400 else 0,257+i,fx(w)) for i,(_,w) in enumerate(IN))
T[b'STAT']=p('>HHHHIHIH',1,1,8,1,20,5,28,259)+b'wght'+p('>HH',256,0)+b''.join(p('>H',10+12*i) for i in range(5))+av
F='Brusseleir Variable';nm=[(0,'Copyright © 2026 Carl Lambert'),(1,F),(2,'Regular'),(3,'1.033;BrusseleirVariable-Regular'),(4,F),(5,'Version 1.033'),(6,'BrusseleirVariable-Regular'),(9,'Carl Lambert'),(13,'This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at: https://openfontlicense.org'),(14,'https://openfontlicense.org'),(25,'BrusseleirVariable'),(256,'Weight')]+[(257+i,x) for i,(x,_) in enumerate(IN)]
if IT:
    nm=[(k,{1:F,2:'Italic',3:'1.033;BrusseleirVariable-Italic',4:F+' Italic',6:'BrusseleirVariable-Italic',25:'BrusseleirVariableItalic'}.get(k,'Italic' if v=='Regular' else v+' Italic' if k>256 else v)) for k,v in nm]
    nm+=[(262,'Italic')]+[(263+i,x) for i,(x,_) in enumerate(IN)]
    av=b''.join(p('>HHHHi',1,0,2 if w==400 else 0,263+i,fx(w)) for i,(_,w) in enumerate(IN))+p('>HHHHi',1,1,0,262,65536)
    nm+=[(268,'Italic')]
    T[b'STAT']=p('>HHHHIHIH',1,1,8,2,20,6,36,262)+b'wght'+p('>HH',256,0)+b'ital'+p('>HH',268,1)+b''.join(p('>H',12+12*i) for i in range(6))+av
r=b'';q=b''
for i,s in nm:s=s.encode('utf-16-be');r+=p('>6H',3,1,0x409,i,len(s),len(q));q+=s
T[b'name']=p('>3H',0,len(nm),6+len(r))+r+q
def ck(d):d+=bytes(-len(d)%4);return sum(U(f'>{len(d)//4}I',d))&0xFFFFFFFF
tg=sorted(T);m=len(tg);es=len(bin(m))-3;sr=16*2**es;h=p('>IHHHH',0x10000,m,sr,es,16*m-sr);o=12+16*m;b=b'';ho=0
for t in tg:
    if t==b'head':ho=o+len(b)
    h+=t+p('>III',ck(T[t]),o+len(b),len(T[t]));b+=T[t]+bytes(-len(T[t])%4)
f=bytearray(h+b);f[ho+8:ho+12]=p('>I',(0xB1B0AFBA-ck(bytes(f)))&0xFFFFFFFF);open(OUT,'wb').write(f);print(len(f),'octets',n,'glyphes')
