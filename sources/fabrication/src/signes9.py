# petits chiffres, ordinaux, minutes et secondes, tiers
_n=[]
for _c,_d in zip('⁰⁴⁵⁶⁷⁸⁹','0456789'):G[_c]=(_pt(_d,.53,0,-18.6),True);_n.append(_c)
for _c,_d in zip('₀₁₂₃₄₅₆₇₈₉','0123456789'):G[_c]=(_pt(_d,.53,0,7),True);_n.append(_c)
G['⁻']=(parse('M0,-29L10,-29'),True);G['⁺']=(parse('M0,-29L11,-29')+parse('M5.5,-34.5L5.5,-23.5'),True)
for _c,_d in(('ᵉ','e'),('ʳ','r')):G[_c]=(_pt(_d,.6,0,-22.6),True)
G['′']=(parse('M4,-40L0,-29.5'),True);G['″']=(parse('M4,-40L0,-29.5')+parse('M12.5,-40L8.5,-29.5'),True)
G['⅓']=(_pt('1',.5,0,-20)+parse('M26.5,-40L8,0')+_pt('3',.5,24.5,0),True)
G['⅔']=(_pt('2',.5,0,-20)+parse('M33.5,-40L15,0')+_pt('3',.5,31.5,0),True)
_n+=['⁻','⁺','ᵉ','ʳ','′','″','⅓','⅔']
for _c in _n:BRG[_c]=(3.5,4.5);EPN[_c]=.76;EPB[_c]=.64
for _c in '⅓⅔':BRG[_c]=(4,4.5);EPN[_c]=.74;EPB[_c]=.6
for _c in '₀₁₂₃₄₅₆₇₈₉':BRG[_c]=(4.6,4.8)
for _c in 'ᵉʳ':BRG[_c]=(4.6,3.5) if _c=='ᵉ' else (4,3.5);EPN[_c]=.74;EPB[_c]=.62
for _c in '′″':BRG[_c]=(3.5,3.5);EPN[_c]=.86;EPB[_c]=.72
SYM+=''.join(_n)
names9={c:'signe-%04X'%ord(c) for c in _n}
ROWS8+=['⁰⁴⁵⁶⁷⁸⁹⁺⁻','₀₁₂₃₄₅₆₇₈₉','ᵉʳ′″⅓⅔']
