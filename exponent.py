# a=int(input("A:"))
# b=int(input("B:"))
# output=1
# for i in range(1,b+1):
#     output=output*a
# print(output)

#
# optimised version:
def power(basevalue, powervalue):
    if powervalue == 0:
        return 1

    if powervalue % 2 == 0:
        return power(basevalue * basevalue, powervalue // 2)
    else:
        return basevalue * power(basevalue*basevalue, (powervalue - 1)/2)

print(power(2, 16))