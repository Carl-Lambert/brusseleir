# espagnol, italien, portugais
acc['~']='M-8.6,1.9C-7.6,-1.4 -6,-2.7 -3.9,-2.7C-.9,-2.7 .9,2.3 3.9,2.3C6,2.3 7.6,1 8.6,-2.3'
for w in ['ñn~','ãa~','õo~','ÑN~','ÃA~','ÕO~','ìi`','òo`','ÌI`','ÒO`']:comp(*w)
for _c,_d in(('¿','?'),('¡','!')):
    _b=bb(G[_d][0]);G[_c]=(tr(G[_d][0],-1,-1,_b[0]+_b[2],-30),True)
G['ª']=(_pt('a',.6,0,-22.6),True);G['º']=(_pt('o',.6,0,-22.6),True)
SIG.update({'¿':(4,4),'¡':(5.5,5.5),'ª':(3.5,4),'º':(3.5,4)})
SYM+='¿¡ªº'
EPN.update({'ª':.74,'º':.74})
names7={'¿':'interrogation-inversee','¡':'exclamation-inversee','ª':'ordinal-feminin','º':'ordinal-masculin'}
