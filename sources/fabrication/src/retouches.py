# J : sommet ramene a la hauteur des capitales ; h : hampe a la hauteur de b d k
def top(ch,k,y):
    c=G[ch][0][k];j=min(range(len(c)),key=lambda i:c[i][-1][1]);a=c[j][-1];b=c[1 if j==0 else j-1][-1]
    t=(y-b[1])/(a[1]-b[1]);c[j]=c[j][:-1]+((b[0]+(a[0]-b[0])*t,y),)
top('J',0,-40);top('h',0,-44.7)
G['g']=(parse('M3.4,13.8C3.4,13.8 7.9,15.7 15.5,15.7C27.8,15.7 27.8,9.2 27.8,-3L27.8,-24C27.8,-27 26,-28.85 23,-28.85L10.5,-28.85C6.6,-28.85 0,-27 0,-11.6C0,.9 9.5,0 13.7,0C19.9,0 25.8,-1.4 27.8,-3.1'),False)
