import os
p='/input/';f=os.listdir(p)[0];a=iter(open(p+f).read().split());n=lambda:int(next(a));w=open('/output/'+f[:-2]+'out','w')
for _ in[0]*n():
 r,c=n(),n();g='#'.join(map(next,[a]*r))+'#'*-~c;d={g.index('S'):0};q=[*d]
 for x in q:
  for y in x-1,x+1,x+~c,x-~c:
   if g[y]>'#'and y not in d:d[y]=d[x]+1;q+=y,
 print(d.get(g.index('E'),-1),file=w)
