# remet d'aplomb les futs presque verticaux
def _droit(ch):
    ps,n=G[ch];ax=[]
    for c in ps:
        q=None
        for s in c:
            if s[0] in 'LC' and q:
                e=s[-1];dx,dy=e[0]-q[0],e[1]-q[1]
                if abs(dy)>5 and abs(dx)<abs(dy)*.06:ax+=[q[0],e[0]]
            if len(s)>1:q=s[-1]
    ax.sort();gr=[]
    for x in ax:
        if gr and x-gr[-1][-1]<.6:gr[-1].append(x)
        else:gr.append([x])
    mid=bb(ps)[2]/2
    cib=[(g[0],g[-1],g[0] if g[0]<mid else g[-1]) for g in gr]
    def f(x):
        for a,b,t in cib:
            if a-.01<=x<=b+.01:return t
        return x
    G[ch]=([[(s[0],)+tuple((f(x),y) for x,y in s[1:]) for s in c] for c in ps],n)
for _c in 'ahnuHJPR':_droit(_c)
