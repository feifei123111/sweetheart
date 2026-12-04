import os,json,re
w=lambda s:re.findall(r'[^\W_]+',s)
L=lambda s:[x.lower()for x in w(s)]
n=lambda s:[x for x in w(s)if x!='I'and x[0].isupper()]
W=lambda s:{x for x in L(s)if len(x)>2}
M=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay hug nap calm vent hype alone game'.split()))
f=os.listdir('/input')[0]
c=json.load(open('/input/'+f,'rb'))
g=c['name'];h=c['history'];m=c['message']
s=W(m)
u=[x[6:]for x in h if x[0]=='u']
r=[z for x in u if W(x)&s for z in n(x)]
t=' '.join([g,M[c['mood']]]+r)+' really'
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':t,'remember':[*dict.fromkeys(n(m))][:10]}))
