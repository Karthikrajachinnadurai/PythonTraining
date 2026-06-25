n=6
for i in range(n):
    if i==0:
        print("* "*((2*n)-1))
    else:
        print((" "*i)+("* "*(n-i))+(" "*((2*i)-2))+"* "*(n-i))
