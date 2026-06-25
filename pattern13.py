n=5
for i in range(n+1):
    if i==0:
        print("_"*(n+1))
    else:
        print("|"+" "*(n-i)+"/")