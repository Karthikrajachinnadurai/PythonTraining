a=int(input())
b=int(input())
output=1
for i in range(2,min(a,b)+1):
    if a%i==0 and b%i==0:
        output=i
print(output)

def gcd(a,b):

