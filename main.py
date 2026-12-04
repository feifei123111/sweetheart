import os,json,re
w=lambda s:re.findall(r'[^\W_]+',s)
n=lambda s:[x for x in w(s)if x!='I'and x[0].isupper()]
W=lambda s:{y for x in w(s)if len(y:=x.lower())>2}
V='yay hug nap calm vent hype alone game'.split()
f=os.listdir('/input')[0]
c=json.load(open('/input/'+f,'rb'))
m=c['message']
json.dump(dict(reply=' '.join([c['name'],V['apadirnxngxconor'.find(c['mood'][1:3])//2]]+n(' '.join(y for x in c['history']if x[0]=='u'and W(y:=x[6:])&W(m))))+' ok',remember=[*{}.fromkeys(n(m))][:10]),open('/output/'+f[:-2]+'out','w'))
