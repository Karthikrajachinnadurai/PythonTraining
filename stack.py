a=["{","[","]","}"]
b=[]
i=0
while i<len(a):
    if a[i]=="[" or a[i]=="{":
        b.append(a[i])
    elif a[i]=="}":
        if b[-1]=="{":
            b.pop()
    elif a[i]=="]":
        if b[-1]=="[":
            b.pop()
    i+=1
if len(b)==0:
    print("True")
else:
    print("False")