n=5
for i in range(n):
    if i<2 or i==n-1:
        print("* "*i)
    else:
        print("* "+("  "*(i-2))+"*")