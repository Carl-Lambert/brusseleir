# jonctions : les traits qui devaient etre alignes le sont exactement (ecarts de moins de 2 milliemes)
def _al(ch,f):
    ps,n=G[ch];G[ch]=([[(s[0],)+tuple(f(*p) for p in s[1:]) for s in c] for c in ps],n)
for _c in 'RP': # haut de la panse et haut du fut ; la barre part de l'axe du fut
    _x=bb(G[_c][0])[0];_al(_c,lambda x,y:(_x if x-_x<.3 else x,-40 if abs(y+40)<.1 else y))
_y=G['G'][0][1][0][1][1];_al('G',lambda x,y:(x,_y if abs(y-_y)<.15 else y))
_al('B',lambda x,y:(x,0 if abs(y)<.35 else -24.25 if abs(y+24.25)<.05 else y))
_t=[p for s in G['T'][0][0] for p in s[1:]] # T : deux traits au lieu d'un aller-retour
G['T']=([[('M',_t[0]),('L',_t[4])],[('M',_t[1]),('L',_t[2])]],G['T'][1])
