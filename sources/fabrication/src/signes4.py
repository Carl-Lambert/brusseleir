# neerlandais : accents manquants, IJ et ij
for w in ['áa´','íi´','óo´','úu´','öo¨','ÁA´','ÍI´','ÓO´','ÚU´','ÖO¨']:comp(*w)
# grand IJ : U au trait gauche coupe ; petit ij : un seul trace, deux points
_X=bb(G['y'][0])[2];_dot=lambda x:'M%g,-40.1L%g,-38.1'%(x,x)
new('Ĳ','M0,-40L0,-20M1,-9.3C3,-2.6 7.5,.4 16,.4C27.8,.4 32,-5 32,-16L32,-40')
new('ĳ','M0,-30L0,-15C0,-6.7 2.4,0 10.8,0C19.7,0 %g,-6.7 %g,-15'%(_X,_X)+_dot(0)
 +'M%g,-30L%g,1C%g,10 %g,14.7 %g,14.7C%g,14.7 %g,13.8 %g,13'%(_X,_X,_X,_X-2.2,_X-10.7,_X-15.2,_X-18.2,_X-19.7)+_dot(_X))
SIG.update({'Ĳ':(5.8,5.8),'ĳ':(5,5)})
names4={'Ĳ':'IJ','ĳ':'ij'}
