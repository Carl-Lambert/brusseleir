import sys,re
sys.path.insert(0,sys.argv[1]+'/src')
import json # dessin.json : les traits dessines dans Illustrator, sans epaisseur
R={int(k):(0,v) for k,v in json.load(open(sys.argv[1]+'/src/dessin.json')).items()}
import os
SWG=float(os.environ.get('SW','5'));FB=max(0,min(1,(SWG-5)/2)) # FB : 0 en normal, 1 en gras
def mix(a2,a5,a7): # valeur entre fin (2), normal (5) et gras (7)
    return a5+(a7-a5)*(SWG-5)/2 if SWG>5 and SWG!=7 else a7 if SWG==7 else a5 if SWG==5 else a2 if SWG==2 else a2+(a5-a2)*(SWG-2)/3
G={} # nom -> (chemins, nouveau)
def old(ch,idx,base,rel=None):
    ps=[[(s[0],)+tuple((x,y-base) for x,y in s[1:]) for s in R[i][1]] for i in idx]
    G[ch]=(ps,False)
def parse(d):
    ps=[]
    for sp in re.findall(r'M[^M]*',d):
        c=[]
        for k,a in re.findall(r'([MLCZ])([^MLCZ]*)',sp):
            n=list(map(float,re.findall(r'-?\d*\.?\d+',a)));c.append((k,)+tuple(zip(n[::2],n[1::2])))
        ps.append(c)
    return ps
def new(ch,d):G[ch]=(parse(d),True)
def tr(ps,sx=1,sy=1,dx=0,dy=0):return [[(s[0],)+tuple((x*sx+dx,y*sy+dy) for x,y in s[1:]) for s in c] for c in ps]
def pts(ps):
    o=[]
    for c in ps:
        p=None
        for s in c:
            if s[0]=='C':
                a,b,e=s[1:]
                for i in range(1,21):
                    t=i/20;u=1-t
                    o.append(tuple(u**3*p[k]+3*u*u*t*a[k]+3*u*t*t*b[k]+t**3*e[k] for k in(0,1)))
            else:o+=s[1:]
            if len(s)>1:p=s[-1]
    return o
def bb(ps):
    q=pts(ps);return min(x for x,_ in q),min(y for _,y in q),max(x for x,_ in q),max(y for _,y in q)
for ch,i,b in [('A',[4,24],606),('B',[56,57,58],606),('C',[93],684.4),('E',[14],606),('F',[12,13],606),('G',[110,241],606.03),('H',[17,18],606),
 ('J',[83],530.1),('M',[50],712.17),('N',[8],692.17),('O',[91],530.05),('P',[48],530.38),('Q',[109,60],606.1),('R',[47,59],606.03),('S',[82],530.05),
 ('T',[9],606),('V',[5],606),('W',[3],606),('Y',[7],685.27),('Z',[21],606),
 ('a',[119,120,121,122],605.7),('b',[54,55],605.75),('c',[108],530.1),('d',[37,38],606.03),('e',[102],605.8),('f',[206,208],366.27),('g',[53],887.93),
 ('h',[129,130],531.03),('i',[240,126],530.25),('j',[207,127],530.25),('l',[161],530.38),('n',[172,173],530.25),('o',[107],530.1),('p',[44],606.06),
 ('q',[39,40],507.47),('t',[163,175],606.03),('u',[165,166],530.25),('w',[2],516.87)]: old(ch,i,b)
new('D','M0,-40L14,-40C27,-40 33.5,-32.5 33.5,-20C33.5,-7.5 27,0 14,0L0,0Z')
new('I','M0,-40L0,0'); new('L','M0,-40L0,0L30,0')
new('K','M0,-40L0,0M28,-40L0,-15.7M9.7,-24.1L30,0')
new('U','M0,-40L0,-16C0,-5 4.2,.4 16,.4C27.8,.4 32,-5 32,-16L32,-40')
new('X','M0,-40L32,0M32,-40L0,0')
new('k','M0,-44.7L0,0M19,-30L0,-11.5M7.2,-18.5L21,0')
A='M%g,-15C%g,-23.3 %g,-30 %g,-30C%g,-30 %g,-23.3 %g,-15L%g,0'
ar=lambda x,w:A%(x,x,x+.092*w,x+.5*w,x+.89*w,x+w,x+w,x+w)
new('m','M0,-30L0,0'+ar(0,19.5)+ar(19.5,19.5))
new('r','M0,-30L0,0M0,-15C0,-23.3 2,-30 10.4,-30C12.7,-30 14.5,-29.6 16,-28.7')
x0=bb(G['S'][0])[0]; G['s']=(tr(G['S'][0],.65,.745,-x0*.65,0),True)
new('v','M0,-30L11.7,0L23.4,-30'); new('x','M0,-30L22,0M22,-30L0,0')
new('y','M0,-30L0,-15C0,-6.7 2.4,0 10.8,0C19.7,0 21.7,-6.7 21.7,-15M21.7,-30L21.7,1C21.7,10 19.5,14.7 11,14.7C6.5,14.7 3.5,13.8 2,13')
new('z','M0,-30L22,-30L0,0L22,0')
new('0','M28,-20C28,-8.7 25.2,.4 14,.4C2.8,.4 0,-8.7 0,-20C0,-31.3 2.8,-40.4 14,-40.4C25.2,-40.4 28,-31.3 28,-20Z')
new('1','M0,-32L11,-40L11,0')
new('2','M1,-33C2.5,-38 6.5,-40.4 13.5,-40.4C22,-40.4 27,-36.5 27,-29.7C27,-23.5 23,-19.3 17,-14.3L0,0L28,0')
new('3','M1.5,-35.5C3.3,-38.8 7,-40.4 13,-40.4C21,-40.4 25.8,-37.2 25.8,-31.3C25.8,-25.5 21.5,-22.5 14,-22.5L9,-22.5M14,-22.5C23,-22.5 28,-19 28,-11.3C28,-3.5 22.3,.4 13.5,.4C6,.4 1.5,-1.8 0,-6')
new('4','M20.5,0L20.5,-40L0,-11L28,-11')
new('5','M25,-40L3,-40L1.8,-23.3C5,-25.2 9,-26 14,-26C23,-26 28,-21.5 28,-13C28,-4 22.5,.4 13.5,.4C6,.4 1.5,-1.8 0,-6')
six='M25.5,-36.5C23,-39.2 19.8,-40.4 15.5,-40.4C4,-40.4 0,-31 0,-17C0,-5 4,.4 14,.4C23.5,.4 28,-4 28,-12C28,-20 23.5,-24 14.5,-24C6.5,-24 1,-21.5 0.05,-15'
new('6',six); G['9']=(tr(parse(six),-1,-1,28,-40),True)
new('7','M0,-40L27,-40L9,0')
new('8','M14,-22.3C6,-22.3 2,-25.3 2,-31.3C2,-37.2 6.5,-40.4 14,-40.4C21.5,-40.4 26,-37.2 26,-31.3C26,-25.3 22,-22.3 14,-22.3C5,-22.3 0,-18.7 0,-11.2C0,-3.5 5,.4 14,.4C23,.4 28,-3.5 28,-11.2C28,-18.7 23,-22.3 14,-22.3Z')
new('.','M0,-1L0,0');new(',','M2,-1L2,0L0,6');new(':','M0,-1L0,0M0,-25L0,-24');new('!','M0,-40L0,-12M0,-1L0,0')
new('?','M0,-33C1.5,-38 5,-40.4 11.5,-40.4C19.5,-40.4 24,-36.8 24,-30.5C24,-21.5 12,-21.5 12,-12M12,-1L12,0')
new('-','M0,-17L15,-17');new("'",'M0,-40L0,-31')
exec(open(sys.argv[1]+'/src/retouches.py').read())
exec(open(sys.argv[1]+'/src/retouches2.py').read())
import os
exec(open(sys.argv[1]+'/src/retouches3.py').read())
exec(open(sys.argv[1]+'/src/retouches4.py').read())
exec(open(sys.argv[1]+'/src/retouches5.py').read())
exec(open(sys.argv[1]+'/src/retouches6.py').read())
exec(open(sys.argv[1]+'/src/retouches7.py').read())
exec(open(sys.argv[1]+'/src/retouches8.py').read())
exec(open(sys.argv[1]+'/src/retouches9.py').read())
exec(open(sys.argv[1]+'/src/retouches10.py').read())
exec(open(sys.argv[1]+'/src/signes.py').read())
A2=G['a'][0];_q=G['q'][0];_x=bb(_q)[2];A1=parse('M%g,-28.8L%g,0'%(_x,_x))+[c for c in _q if bb([c])[2]-bb([c])[0]>5] # les deux formes du a
if os.environ.get('CURS'): # a a un seul etage, panse du q
    _q=G['q'][0];_x=bb(_q)[2];G['a']=(parse('M%g,-28.8L%g,0'%(_x,_x))+[c for c in _q if bb([c])[2]-bb([c])[0]>5],True)
acc={'´':'M-8.6,2.7L8.6,-2.7','`':'M-8.6,-2.7L8.6,2.7','^':'M-9,2.7L0,-3L9,2.7','¨':'M-6,-1L-6,1M6,-1L6,1'}
ced=R[51][1]
acc.update({'´':'M-5.4,2.5L5.4,-2.5','`':'M-5.4,-2.5L5.4,2.5','^':'M-6.6,2.4L0,-2.6L6.6,2.4'})
def comp(ch,base,a):
    ps=G[base][0]
    if base=='i':ps=ps[:1]
    b=bb(ps);cx=(b[0]+b[2])/2
    if a=='ç':
        e=[[(s[0],)+tuple((x-972.71+cx,y-516.41+1.5) for x,y in s[1:]) for s in ced][::1]]
    else: e=tr(parse(acc[a]),1,1,cx,(-40 if base in'ilbdfhkt' and base!='i' or base.isupper() else -30)-10.5)
    G[ch]=(ps+e,True)
for w in ['ÉE´','ÈE`','ÊE^','ÀA`','ÇCç','ée´','èe`','êe^','ëe¨','àa`','âa^','çcç','îi^','ïi¨','ôo^','ùu`','ûu^']:comp(*w)
exec(open(sys.argv[1]+'/src/signes2.py').read())
exec(open(sys.argv[1]+'/src/signes3.py').read())
exec(open(sys.argv[1]+'/src/signes4.py').read())
exec(open(sys.argv[1]+'/src/signes5.py').read())
exec(open(sys.argv[1]+'/src/signes6.py').read())
exec(open(sys.argv[1]+'/src/signes7.py').read())
NV8=[];BRG={};EPB={}
exec(open(sys.argv[1]+'/src/signes8.py').read())
exec(open(sys.argv[1]+'/src/signes9.py').read())
exec(open(sys.argv[1]+'/src/signes10.py').read())
for c in G:
    ps,n=G[c];G[c]=(tr(ps,dx=-bb(ps)[0]),n)
dd=lambda ps:''.join(s[0]+' '.join(f'{x:.2f},{y:.2f}' for x,y in s[1:]) for c in ps for s in c)
W=900;BL,OR='#59a7db','#e8743b'
names={'.':'point',',':'virgule',':':'deux-points','!':'exclamation','?':'interrogation','-':'tiret',"'":'apostrophe','«':'guillemet-ouvrant','»':'guillemet-fermant','(':'parenthese-ouvrante',')':'parenthese-fermante',';':'point-virgule','–':'tiret-moyen','—':'tiret-long','…':'suspension','@':'arobase','&':'esperluette','%':'pourcent','+':'plus','=':'egal','"':'guillemet-droit','“':'guillemet-anglais-ouvrant','”':'guillemet-anglais-fermant'}
names.update(globals().get('names3',{}));names.update(names4);names.update(names5);names.update(names6);names.update(names7);names.update(names8);names.update(names9)
def sheet(color):
    o=[];y=100
    def g(c,x,y,col,id=True):
        ps,n=G[c];i=names.get(c,('chiffre-'+c) if c.isdigit() else c)
        sw=f' stroke-width="{5*EPN[c]:g}"' if c in EPN else ''
        at='id="'+i+'" ' if id else ''
        if c in 'ÅåŮů':return f'<g {at}transform="translate({x:.2f} {y})" stroke="{col}"><path d="{dd(ps[:-1])}"/><path stroke-width="3.8" d="{dd(ps[-1:])}"/></g>'
        return f'<g {at}transform="translate({x:.2f} {y})" stroke="{col}"{sw}><path d="{dd(ps)}"/></g>'
    for row in ['ABCDEFGHIJKLM','NOPQRSTUVWXYZ','abcdefghijklm','nopqrstuvwxyz',"0123456789.,:!?-'",'œæŒÆ«»();"“”','üÿÜŸ–—…@&%+=','ÀÇÉÈÊ'+''.join(globals().get('names3',{})),'àâçéèêëîïôùû','ĲĳÁÍÓÚÖáíóúö','äÄßẞ„‚‘’*#[]',_FF+_FI+_FL+_TT+_CH+_CK+_ST,'©®™•½¼²_~','<>\\^`{|}','ñÑ¿¡ìòÌÒãõÃÕªº']+ROWS8:
        st=88 if _CH in row else 80 if row in ROWS8 and len(row)<11 else min(64,800/len(row))
        for k,c in enumerate(row):
            b=bb(G[c][0]);o.append(g(c,50+st*(k+.5)-b[2]/2,y,(OR if G[c][1] else BL) if color else '#1d1d1b'))
        y+=85
    if color:
        y+=10
        for line in ['Capitale de mon cœur','Voyez le brick géant','KIWI DUX LUXE 2026']:
            x=60
            for c in line:
                if c==' ':x+=14.5;continue
                r=[l for l in 'TVY' if l==c]
                o.append(g(c,x,y,'#1d3a4a',False));x+=bb(G[c][0])[2]+(9 if not r else 6)
            y+=80
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {y-20}" width="{W}" height="{y-20}">'+(f'<rect width="{W}" height="{y-20}" fill="#fff"/>' if color else '')+'<g fill="none" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">'+'\n'.join(o)+'</g></svg>'
open(sys.argv[2]+'/alphabet-apercu.svg','w').write(sheet(1))
open(sys.argv[2]+'/alphabet-complet.svg','w').write(sheet(0))
