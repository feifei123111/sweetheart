import os,json,re
w=lambda s:re.findall(r'[^\W_]+',s)
L=lambda s:[x.lower()for x in w(s)]
n=lambda s:[x for x in w(s)if x!='I'and x[0].isupper()]
M=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay hug nap calm vent hype alone game'.split()))
f=os.listdir('/input')[0]
c=json.load(open('/input/'+f,'rb'))
g=c['name'];h=c['history'];m=c['message']
s={x for x in L(m)if len(x)>2}
u=[x[6:]for x in h if x[0]=='u']
r=[z for x in u if{y for y in L(x)if len(y)>2}&s for z in n(x)]
t=' '.join([g,M[c['mood']]]+r)
v=[x[11:] for x in h if x[0]=='c']
if v and L(t)==L(v[-1]):t+=' really'
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':t,'remember':[*dict.fromkeys(n(m))][:10]})+'\n')
