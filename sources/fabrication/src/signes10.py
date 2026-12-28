# chiffres elzeviriens (option onum) : 0 1 2 a hauteur d'x, 3 4 5 7 9 descendent, 6 8 montent
OS={d:chr(0xE020+int(d)) for d in '0123456789'}
def _os(d,ps):G[OS[d]]=(ps,True)
_os('0',tr(G['0'][0],.95,.74));_os('1',parse('M0,-23.2L10,-29.6L10,0'));_os('2',tr(G['2'][0],.89,.74))
for _d in '34579':_os(_d,tr(G[_d][0],dy=10.4))
for _d in '68':_os(_d,G[_d][0])
for _d in '0235689':BRG[OS[_d]]=(4.5,4.5)
BRG[OS['1']]=(5.5,7);BRG[OS['4']]=BRG[OS['7']]=(3.5,3.5)
