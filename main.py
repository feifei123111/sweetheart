import glob,json,os,re
w=lambda s:re.findall(r'[^\W_]+',s)
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
def n(s):return[x for x in w(s)if x!='I'and x[0].isupper()]
p=glob.glob('/input/*.in')
o='/output/'+p[0][7:-3]+'.out'
try:
 c=json.load(open(p[0],encoding='utf8'))
 d=c.get
 g=d('name')or'';m=d('message')or'';h=d('history')or[]
 u=[x[6:]for x in h if x[:6]=='user: '];v=[x[11:]for x in h if x[:11]=='companion: ']
 s={x.lower()for x in w(m)if len(x)>2}
 b=[x for x in u if{y.lower()for y in w(x)if len(y)>2}&s]
 r=[z for x in b for z in n(x)]
 t=g+', '+M.get(d('mood'),'yay')+'! tell me.'
 if r:t+=' i remember '+' and '.join(r)+'.'
 if v and[x.lower()for x in w(t)]==[x.lower()for x in w(v[-1])]:t+=' really.'
 e=['mentioned '+z for z in dict.fromkeys(n(m))]
 a={'reply':t,'remember':e[:10]}
except Exception:a={'reply':'x','remember':[]}
os.makedirs('/output',exist_ok=True)
open(o,'w').write(json.dumps(a)+'\n')
