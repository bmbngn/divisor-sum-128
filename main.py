from glob import*
from math import*;del pow
B=range(2,38)
def R(n,c=1):
 y=x=2;r=g=q=1
 while g<2:
  x=y;k=r
  for _ in[0]*r:y=(y*y+c)%n
  while k*(g<2)>0:
   for _ in[0]*32:y=(y*y+c)%n;q=q*(x-y)%n
   g=gcd(q,n);k-=32
  r*=2
 if g==n:
  while(g:=gcd(x-(y:=(y*y+c)%n),n))<2:0
 return g if g<n else R(n,c+1)
def F(n):
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 if all(a%n<1 or(x:=pow(a,d,n))in(1,n-1)or any((x:=x*x%n)==n-1 for _ in[0]*~-s)for a in B):return[n]
 return F(r)*2 if(r:=isqrt(n))*r==n else F(d:=R(n))+F(n//d)
open(f'/output/{(f:=glob("/input/*")[0])[7:-3]}.out','w').write('\n'.join((L:=F(int(v)))and str(prod((p**-~L.count(p)-1)//(p-1)for p in set(L)))for v in open(f).read().split()[1:]))
