import os,sys
from math import gcd,isqrt
P=(2,3,5,7,11,13,17,19,23,29,31,37)
B=(2,325,9375,28178,450775,9780504,1795265022)
def isp(n):
 d=n-1;s=0
 while d%2==0:d//=2;s+=1
 for a in B:
  a%=n
  if not a:continue
  x=pow(a,d,n)
  if x in (1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return 0
 return 1
def rho(n):
 if n%2==0:return 2
 c=1
 while 1:
  x=2;y=2;d=1
  while d==1:x=(x*x+c)%n;y=(y*y+c)%n;y=(y*y+c)%n;d=gcd(x-y,n)
  if d<n:return d
  c+=1
def fac(n,o):
 if n==1:return
 if isp(n):o[n]=o.get(n,0)+1;return
 r=isqrt(n)
 if r*r==n and isp(r):o[r]=o.get(r,0)+2;return
 d=rho(n);fac(d,o);fac(n//d,o)
def sigma(x):
 o={};n=x
 for p in P:
  while n%p==0:n//=p;o[p]=o.get(p,0)+1
 if n>1:fac(n,o)
 s=1
 for p,e in o.items():s*=(p**(e+1)-1)//(p-1)
 return s
def main():
 ip='/input'
 try:f=os.listdir(ip)[0]
 except Exception:f=''
 if f and os.path.isdir('/output'):
  data=open(os.path.join(ip,f)).read().split()
  out=os.path.join('/output',os.path.splitext(f)[0]+'.out')
 else:
  data=sys.stdin.read().split();out=''
 ns=data[0]
 xs=list(map(int,data[1:1+int(ns)]))
 c={};r=[]
 for x in xs:
  if x not in c:c[x]=sigma(x)
  r.append(str(c[x]))
 txt='\n'.join(r)+'\n'
 if out:open(out,'w').write(txt)
 else:sys.stdout.write(txt)
main()
