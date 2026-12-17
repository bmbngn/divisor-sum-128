from glob import*
from math import gcd,isqrt,prod
B=2,3,5,7,11,13,17,19,23,29,31,37
def R(n):
 c=1
 while 1:
  y=x=2;r=g=q=1
  while g<2:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r*(g<2):
    s=y
    for _ in range(99):y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=99
   r*=2
  if g==n:
   g=1
   while g<2:s=(s*s+c)%n;g=gcd(x-s,n)
  if g<n:return g
  c+=1
def F(n):
 if n in B:return[n]
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in B:
  if(x:=pow(a,d,n))not in(1,n-1)and all((x:=x*x%n)!=n-1 for _ in range(s-1)):break
 else:return[n]
 if(r:=isqrt(n))*r==n:return F(r)*2
 return F(d:=R(n))+F(n//d)
f=glob('/input/*.in')[0];C={}
open(f'/output/{f[7:-3]}.out','w').write('\n'.join(str(C.get(v)or C.setdefault(v,(lambda L:prod((p**(L.count(p)+1)-1)//(p-1)for p in set(L)))(F(int(v)))))for v in open(f).read().split()[1:])+'\n')
