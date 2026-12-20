import os,sys
from math import gcd
from multiprocessing import Pool
def m(n):
 d=n-1;s=0
 while d%2<1:d//=2;s+=1
 return all(pow(a,d,n)in(1,n-1)or any(pow(a,d<<i,n)==n-1 for i in range(1,s))for a in range(2,38))
def r(n):
 y=2;c=1;b=8 if n<1e15 else 128
 while 1:
  g=q=e=1
  while g<2:
   x=y
   for _ in range(e):y=(y*y+c)%n
   k=0
   while k<e and g<2:
    for _ in range(b):y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=b
   e*=2
  if g<n:return g
  y+=1;c+=1
def h(n,d):
 if n<1000 or m(n):d[n]=d.get(n,0)+1
 else:x=r(n);h(x,d);h(n//x,d)
def s(n):
 r=1
 for p in range(2,1000):
  if p*p>n:break
  e=0
  while n%p<1:n//=p;e+=1
  if e:r*=(p**(e+1)-1)//(p-1)
 if n>1:
  d={};h(n,d)
  for p,e in d.items():r*=(p**(e+1)-1)//(p-1)
 return r
def v(t):
 a=[*map(int,t.split())];a=a[1:a[0]+1];c=os.cpu_count()or 1
 if len(a)>3 and c>1:
  with Pool(min(8,c))as w:r=w.map(s,a,1)
 else:r=list(map(s,a))
 return'\n'.join(map(str,r))+'\n'
if __name__=='__main__':
 i=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
 try:x=os.listdir(i)[0]
 except:x=''
 if x:open(f'{o}/{x[:-3]}.out','w').write(v(open(f'{i}/{x}').read()))
 else:print(v(sys.stdin.read()),end='')
