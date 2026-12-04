import os,json,re
w=lambda s:re.findall(r'[^\W_]+',s)
n=lambda s:[x for x in w(s)if x!='I'and x[0].isupper()]
W=lambda s:{x.lower()for x in w(s)if len(x.lower())>2}
M=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay hug nap calm vent hype alone game'.split()))
f=os.listdir('/input')[0]
c=json.load(open('/input/'+f,'rb'))
g=c['name'];h=c['history'];m=c['message']
s=W(m)
r=[z for x in h if x[0]=='u'and W(x[6:])&s for z in n(x[6:])]
t=' '.join([g,M[c['mood']]]+r)+' ok'
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':t,'remember':[*dict.fromkeys(n(m))][:10]}))
