a=int(input())
b=int(input())
i=max(a,b)
while i>=max(a,b):
    if i%a==0 and i%b==0:
        print(i)
        break
    i+=1
