# python3 ufo.py police.ttf d.pk sortie.ufo : export modifiable (UFO 3)
# calque principal : le contour final ; calque de fond : la ligne d'axe de chaque trait, sans epaisseur
import sys,struct,pickle,plistlib,os,re
U=struct.unpack;F,PK,OUT=sys.argv[1:4]
d=open(F,'rb').read();T={}
for i in range(U('>H',d[4:6])[0]):
    t,_,o,l=U('>4sIII',d[12+16*i:28+16*i]);T[t.decode()]=d[o:o+l]
u16=lambda b,o,n=1:U(f'>{n}H',b[o:o+2*n]);N=u16(T['maxp'],4)[0]
post=T['post'];q=34+2*N;NM=[]
while q<len(post):NM.append(post[q+1:q+1+post[q]].decode());q+=post[q]+1
assert len(NM)==N
c=T['cmap'];s=c[U('>I',c[8:12])[0]:];n=u16(s,6)[0]//2;UNI={}
E,B,D=(u16(s,14+k*2*n+(2 if k else 0),n) for k in(0,1,2))
for a,b,z in zip(E,B,D):
    for x in range(b,a+1):
        if x<65535:UNI.setdefault((x+z)&65535,[]).append(x)
loca=U(f'>{N+1}I',T['loca']);G=[]
for i in range(N):
    b=T['glyf'][loca[i]:loca[i+1]];cs=[]
    if b:
        k=U('>h',b[:2])[0];e=u16(b,10,k);n=e[-1]+1;p=10+2*k;p+=2+u16(b,p)[0];fl=[]
        while len(fl)<n:
            f=b[p];p+=1;fl.append(f)
            if f&8:fl+=[f]*b[p];p+=1
        XY=[]
        for sh,sa in((2,16),(4,32)):
            v=0;L=[]
            for f in fl:
                if f&sh:v+=b[p]*(1 if f&sa else -1);p+=1
                elif not f&sa:v+=U('>h',b[p:p+2])[0];p+=2
                L.append(v)
            XY.append(L)
        P=list(zip(XY[0],XY[1],[f&1 for f in fl]));a=0
        for z in e:cs.append(P[a:z+1]);a=z+1
    G.append((cs,u16(T['hmtx'],4*i)[0]))
dump,kern=pickle.load(open(PK,'rb'));assert [x[2] for x in dump]==[g[1] for g in G]
os.makedirs(OUT+'/glyphs');os.makedirs(OUT+'/glyphs.background')
pl=lambda n,o:plistlib.dump(o,open(f'{OUT}/{n}','wb'),sort_keys=False)
num=lambda v:('%.2f'%v).rstrip('0').rstrip('.')
pt=lambda x,y,t='':f'      <point x="{num(x)}" y="{num(y)}"'+(f' type="{t}"' if t else '')+'/>'
fn=lambda n:re.sub('([A-Z])',r'\1_',n).replace('.notdef','_notdef')+'.glif'
def glif(n,adv,un,cs):
    o=['<?xml version="1.0" encoding="UTF-8"?>',f'<glyph name="{n}" format="2">',f'  <advance width="{adv}"/>']+[f'  <unicode hex="{x:04X}"/>' for x in un]
    if cs:o+=['  <outline>']+[l for c in cs for l in ['    <contour>']+c+['    </contour>']]+['  </outline>']
    return '\n'.join(o+['</glyph>',''])
bg={}
for i,(cs,adv) in enumerate(G):
    C=[]
    for c in cs: # points TrueType -> qcurve
        L=[]
        for j,(x,y,on) in enumerate(c):L.append(pt(x,y,('line' if c[j-1][2] else 'qcurve') if on else ''))
        C.append(L)
    open(f'{OUT}/glyphs/{fn(NM[i])}','w').write(glif(NM[i],adv,UNI.get(i,[]),C))
    A=[]
    for path,w in dump[i][1]:
        L=[];cl=path[-1][0]=='Z'
        for z in path:
            if z[0]=='M':L.append(pt(*z[1],'line' if cl else 'move'))
            elif z[0]=='L':L.append(pt(*z[1],'line'))
            elif z[0]=='C':L+=[pt(*z[1]),pt(*z[2]),pt(*z[3],'curve')]
        A.append(L)
    if A:bg[NM[i]]=fn(NM[i]);open(f'{OUT}/glyphs.background/{fn(NM[i])}','w').write(glif(NM[i],adv,[],A))
pl('metainfo.plist',{'creator':'be.brusseleir-font.fabrication','formatVersion':3})
pl('layercontents.plist',[['public.default','glyphs'],['public.background','glyphs.background']])
pl('glyphs/contents.plist',{n:fn(n) for n in NM});pl('glyphs.background/contents.plist',bg)
pl('lib.plist',{'public.glyphOrder':NM})
K={}
for (a,b),v in sorted(kern.items()):
    if v:K.setdefault(NM[a],{})[NM[b]]=v
pl('kerning.plist',K)
nt=T['name'];cn,so=u16(nt,2,2);nam={}
for i in range(cn):
    r=u16(nt,6+12*i,6);nam[r[3]]=nt[so+r[5]:so+r[5]+r[4]].decode('utf-16-be')
o=T['OS/2'];h=T['hhea'];S=lambda b,k:U('>h',b[k:k+2])[0];it=u16(T['head'],44)[0]&2;sty=nam.get(17,nam[2])
pl('fontinfo.plist',{'familyName':nam.get(16,nam[1]),'styleName':sty,'styleMapFamilyName':nam[1],'styleMapStyleName':nam[2].lower(),
 'versionMajor':1,'versionMinor':int(nam[5].split('.')[1]),'copyright':nam[0],'unitsPerEm':1000,'ascender':S(o,68),'descender':S(o,70),'xHeight':S(o,86),'capHeight':S(o,88),
 'italicAngle':U('>i',post[4:8])[0]/65536,'postscriptFontName':nam[6],'postscriptUnderlinePosition':S(post,8),'postscriptUnderlineThickness':S(post,10),
 'openTypeNameDesigner':nam[9],'openTypeNameLicense':nam[13],'openTypeNameLicenseURL':nam[14],'openTypeOS2WeightClass':u16(o,4)[0],'openTypeOS2WidthClass':5,'openTypeOS2Type':[],
 'openTypeOS2TypoAscender':S(o,68),'openTypeOS2TypoDescender':S(o,70),'openTypeOS2TypoLineGap':S(o,72),'openTypeOS2WinAscent':u16(o,74)[0],'openTypeOS2WinDescent':u16(o,76)[0],
 'openTypeHheaAscender':S(h,4),'openTypeHheaDescender':S(h,6),'openTypeHheaLineGap':S(h,8)})
# --- options OpenType, relues dans la police
g=T['GSUB'];so,fo,lo=u16(g,4,3)
def cov(b):
    f,k=u16(b,0,2)
    if f==1:return list(u16(b,4,k))
    return [x for i in range(k) for a,z,_ in[u16(b,4+6*i,3)] for x in range(a,z+1)]
LK=[];cl=lambda s:'['+' '.join(NM[x] for x in s)+']' if len(s)>1 else NM[s[0]]
for i in range(u16(g,lo)[0]):
    b=g[lo+u16(g,lo+2+2*i)[0]:];ty,_,k=u16(b,0,3);R=[]
    for z in u16(b,6,k):
        x=b[z:]
        if ty==1:
            assert u16(x,0)[0]==2;R+=[f'sub {NM[a]} by {NM[v]};' for a,v in zip(cov(x[u16(x,2)[0]:]),u16(x,6,u16(x,4)[0]))]
        elif ty==4:
            for a,w in zip(cov(x[u16(x,2)[0]:]),u16(x,6,u16(x,4)[0])):
                y=x[w:]
                for v in u16(y,2,u16(y,0)[0]):
                    m=y[v:];r,k2=u16(m,0,2);R.append(f'sub {NM[a]} '+' '.join(NM[t] for t in u16(m,4,k2-1))+f' by {NM[r]};')
        else:
            assert ty==6 and u16(x,0)[0]==3;p=2;P=[]
            for _ in range(3):
                k3=u16(x,p)[0];P.append([cl(cov(x[t:])) for t in u16(x,p+2,k3)]);p+=2+2*k3
            k3=u16(x,p)[0];bt,inp,la=P;w=' '.join(bt[::-1]+[inp[0]+"'"+(f' lookup L{u16(x,p+4)[0]}' if k3 else '')]+la);R.append(('sub ' if k3 else 'ignore sub ')+w+';')
    LK.append((ty,R))
SUBS={int(m) for _,R in LK for r in R for m in re.findall(r'lookup L(\d+)',r)} # appelees par les fractions : a definir d'abord
fe=['# Options eteintes par defaut. Le crenage est dans kerning.plist.','languagesystem DFLT dflt;','languagesystem latn dflt;','']
for i in sorted(range(len(LK)),key=lambda i:(i not in SUBS,i)):fe+=[f'lookup L{i} {{']+['  '+r for r in LK[i][1]]+[f'}} L{i};','']
for i in range(u16(g,fo)[0]):
    t=g[fo+2+6*i:fo+6+6*i].decode();b=g[fo+u16(g,fo+6+6*i)[0]:];fe+=[f'feature {t} {{']+[f'  lookup L{k};' for k in u16(b,4,u16(b,2)[0])]+[f'}} {t};','']
open(OUT+'/features.fea','w').write('\n'.join(fe))
print(nam[4],N,'glyphes',len(bg),'axes',sum(map(len,K.values())),'paires',len(LK),'options')
