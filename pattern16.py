n=5
for i in range(1,n+1):
    if i==1:
        print("* "+"  "*(2*n-2)+"*")
    elif i==n:
        print("* "*2*n)
    else:
        print("*"+" "*(2*i-3)+"* "+"  "*(2*n-2*i)+"*"+" "*(2*i-3)+"*")
