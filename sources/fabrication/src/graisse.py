# ajustements selon l'epaisseur ; rien ne change pour 5
import os
SW=float(os.environ.get('SW','5'));EX=.9*FB
def dec(ch,ids,dx=0,dy=0):
    dx*=FB;dy*=FB # deplacements prevus pour le gras
    ps,n=G[ch];G[ch]=([tr([c],dx=dx,dy=dy)[0] if i in ids else c for i,c in enumerate(ps)],n)
if SW>5:
    for c in 'ij':dec(c,[1],dy=-1.6)
    for c in G:
        d=unicodedata.normalize('NFD',c)
        if len(d)==2 and d[1] not in '\u0327\u0328\u0326\u030a' and c not in 'ďťľĽ':
            n=len(G[c][0]);k=2 if d[1] in '\u0308\u030b' else 1;dec(c,range(n-k,n),dy=-1.8)
    dec('ĳ',[1,3],dy=-1.6)
    if 'ß' in G:dec('\ufb01',[2],dy=-1.6);dec('„',[1],dx=1.6)
    for c in '«»':dec(c,[1],dx=2)
    for c in '"“”':dec(c,[1],dx=1.6)
    for c in '€¥':dec(c,[1],dy=-.9);dec(c,[2],dy=.9)
if '″' in G and SW>5:dec('″',[1],dx=1.4)
if '•' in G and SW!=5:_puce(*((3.6,) if SW==7 else (3.1,) if SW>5 else (2.6,1.2)))
if NV8 and SW>5:
    for c in 'ĢĶķĻļŅņŖŗŢţȘșȚț':
        if c in G:dec(c,[len(G[c][0])-1],dy=1.7)
    if NV8:
        for c in 'ďľ':dec(c,[len(G[c][0])-1],dx=1.6)
        dec('ť',[len(G['ť'][0])-1],dx=.8,dy=-1);dec('ģ',[len(G['ģ'][0])-1],dy=-1.8);dec('ĥ',[len(G['ĥ'][0])-1],dx=2.6,dy=.6);dec('ĺ',[len(G['ĺ'][0])-1],dy=.5)
def ep(c):return SW*mix(.8 if c=='®' else 1,EPN.get(c,1),{**EPB,'§':.82,'°':.76,'*':.76,'#':.82,'©':.66,'®':.42,'²':.64,'½':.6,'¼':.6,'™':.6,'ª':.62,'º':.62}.get(c,1))
if SW<5: # ae : la panse du a va toucher la courbe du e
    ps,n=G['æ'];e=pts([ps[-1]])
    for i in(0,):
        c=ps[i];q=c[-1][-1];t=min(e,key=lambda p:(p[0]-q[0])**2+(p[1]-q[1])**2)
        print('ae ecart',round(((t[0]-q[0])**2+(t[1]-q[1])**2)**.5,2));ps[i]=c+[('L',t)]
