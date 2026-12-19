import sys, os, math, random
sys.setrecursionlimit(10000)
# deterministic Miller-Rabin for <2^64 (known 7-base set)
BASES=(2,325,9375,28178,450775,9780504,1795265022)
def is_prime(n):
    if n<2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0: return n==p
    d=n-1; r=0
    while d%2==0: d//=2; r+=1
    for a in BASES:
        if a%n==0: continue
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(r-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def rho(n):
    if n%2==0: return 2
    if n%3==0: return 3
    while True:
        x=random.randrange(2,n); c=random.randrange(1,n); y=x; d=1
        while d==1:
            x=(x*x+c)%n; y=(y*y+c)%n; y=(y*y+c)%n
            d=math.gcd(abs(x-y),n)
        if d!=n: return d
def factor(n,out):
    if n==1: return
    if is_prime(n): out.append(n); return
    d=rho(n); factor(d,out); factor(n//d,out)
def sigma(x):
    if x==1: return 1
    fs=[]; factor(x,fs); fs.sort()
    res=1; i=0
    while i<len(fs):
        j=i
        while j<len(fs) and fs[j]==fs[i]: j+=1
        p=fs[i]; e=j-i
        res*= (p**(e+1)-1)//(p-1); i=j
    return res
def solve(data):
    nums=list(map(int,data.split()))
    if not nums: return b""
    n=nums[0]; xs=nums[1:1+n]
    random.seed(1234567)
    return ("\n".join(str(sigma(x)) for x in xs)+"\n").encode()
def main():
    in_dir=os.environ.get("MAKEFUN_INPUT_DIR","/input")
    out_dir=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
    try:
        names=[f for f in os.listdir(in_dir) if f.endswith(".in")]
    except OSError:
        names=[]
    if names:
        os.makedirs(out_dir,exist_ok=True)
        for name in names:
            with open(os.path.join(in_dir,name),"rb") as fh:
                data=fh.read()
            with open(os.path.join(out_dir,name[:-3]+".out"),"wb") as fh:
                fh.write(solve(data))
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))
if __name__=="__main__": main()
