import json as j,re,os
W=re.compile(r'[^\W_]+').findall
N=lambda s:[w for w in W(s)if w[0].isupper()]
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'safe','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
E=os.getenv
I=E('MAKEFUN_INPUT_DIR','/input');O=E('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
n,m,H,g=j.load(open(I+'/'+f,'rb')).values()
s={w for w in W(g.lower())if w[2:]}
R=[]
for x in H:
 if x[0]>'t'and set(W(x[6:].lower()))&s:R+=N(x[6:])
r=f"Oh {n},{M[m]}!x "+' '.join(R)
open(O+'/%s.out'%f[:-3],'w').write(j.dumps({'reply':r,'remember':N(g)}))
