import sys
from operator import add
input = sys.stdin.buffer.readline

def main():
    n,m=map(int,input().split())
    a=list(map(int,input().split()))
    pos=[0]*(n+1)
    for i,x in enumerate(a):
        pos[x]=i
    b=[pos[x] for x in map(int,input().split())]
    inv=[0]*n
    for i,x in enumerate(b):
        inv[x]=i
    
    B=64
    k=(n+B-1)//B
    t=[[0]*(k+1) for _ in range(k+1)]
    
    for i, x in enumerate(b):
        row = t[i // B + 1]
        j = x // B + 1
        while j <= k:
            row[j] += 1
            j += j & -j

    for i in range(1, k + 1):
        p = i + (i & -i)
        if p <= k:
            t[p] = list(map(add, t[p], t[i]))

    up=[[] for _ in range(k+1)]
    down=[[] for _ in range(k+1)]
    for i in range(1,k+1):
        j=i
        while j<=k:
            up[i].append(j)
            j+=j&-j
        j=i
        while j:
            down[i].append(j)
            j-=j&-j

    def change(y1,y2,x1,x2):
        u=up[y1]
        v=up[y2]
        p=up[x1]
        q=up[x2]
        i=len(u)-1
        j=len(v)-1
        while i>=0 and j>=0 and u[i]==v[j]:
            i-=1
            j-=1
        z=len(p)-1
        w=len(q)-1
        while z>=0 and w>=0 and p[z]==q[w]:
            z-=1
            w-=1
        p=p[:z+1]
        q=q[:w+1]
        for y in u[:i+1]:
            row=t[y]
            for x in p: row[x]-=1
            for x in q: row[x]+=1
        for y in v[:j+1]:
            row=t[y]
            for x in p: row[x]+=1
            for x in q: row[x]-=1

    def rect(y1,y2,x1,x2):
        u=down[y2]
        v=down[y1]
        p=down[x2]
        q=down[x1]
        i=len(u)-1
        j=len(v)-1
        while i>=0 and j>=0 and u[i]==v[j]:
            i-=1
            j-=1
        z=len(p)-1
        w=len(q)-1
        while z>=0 and w>=0 and p[z]==q[w]:
            z-=1
            w-=1
        p=p[:z+1]
        q=q[:w+1]
        ans=0
        for y in u[:i+1]:
            row=t[y]
            for x in p: ans+=row[x]
            for x in q: ans-=row[x]
        for y in v[:j+1]:
            row=t[y]
            for x in p: ans-=row[x]
            for x in q: ans+=row[x]
        return ans

    out=[]
    for _ in range(m):
        q=list(map(int,input().split()))
        if q[0]==2:
            _,i,j=q
            i-=1;j-=1
            x,y=b[i],b[j]
            if i//B!=j//B and x//B!=y//B:
                change(i//B+1,j//B+1,x//B+1,y//B+1)
            b[i],b[j]=y,x
            inv[x],inv[y]=j,i
        else:
            _,lx,rx,ly,ry=q
            lx-=1;ly-=1
            ans = 0
            if rx - lx <= 64:
                for y in inv[lx:rx]:
                    if ly <= y < ry:
                        ans += 1
            elif ry - ly <= 64:
                for x in b[ly:ry]:
                    if lx <= x < rx:
                        ans += 1
            else:
                xl, xr = (lx + 32) >> 6, (rx + 32) >> 6
                yl, yr = (ly + 32) >> 6, (ry + 32) >> 6
                ans = rect(yl, yr, xl, xr)
                left, right = xl << 6, xr << 6
                lo, hi = yl << 6, yr << 6

                if lx < left:
                    for y in inv[lx:left]:
                        if lo <= y < hi:
                            ans += 1
                else:
                    for y in inv[left:lx]:
                        if lo <= y < hi:
                            ans -= 1
                if rx > right:
                    for y in inv[right:rx]:
                        if lo <= y < hi:
                            ans += 1
                else:
                    for y in inv[rx:right]:
                        if lo <= y < hi:
                            ans -= 1

                if ly < lo:
                    for x in b[ly:lo]:
                        if lx <= x < rx:
                            ans += 1
                else:
                    for x in b[lo:ly]:
                        if lx <= x < rx:
                            ans -= 1
                if ry > hi:
                    for x in b[hi:ry]:
                        if lx <= x < rx:
                            ans += 1
                else:
                    for x in b[ry:hi]:
                        if lx <= x < rx:
                            ans -= 1
            out.append(str(ans))
    sys.stdout.write("\n".join(out))

main()
