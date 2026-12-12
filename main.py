from bisect import*
import os
p='/input/'
f,=os.listdir(p)
d=map(int,open(p+f).read().split())
o=''
for _ in[0]*next(d):
 t=[]
 for x in map(next,[d]*next(d)):
  i=bisect_left(t,x);t[i:i+1]=[x]
 o+=str(len(t))+'\n'
open('/output/'+f[:-2]+'out','w').write(o)