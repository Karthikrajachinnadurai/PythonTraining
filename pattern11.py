n=int(input())
m=int(input())
for i in range(n):
    if i==0 or i==n-1:
        print("* "*m)
    else:
        print("* "+("0 "*(m-2))+"*")