n=list(map(int,input().split()))
s=0
for i in range(len(n)):
    if(n[i]==0):
        s=s+1
print(s)