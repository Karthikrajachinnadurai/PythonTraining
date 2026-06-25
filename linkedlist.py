class node:
    def __init__(self, data):
        self.data = data
        self.next = None


n1 = node(10)
n2 = node(20)
n3 = node(30)
n4 = node(40)
n5 = node(50)

n1.next = n2
n2.next = n3
n3.next = n4
n4.next = n5

temp = n1
new_node = node(100)
while temp is not None:
    print(temp.data)
    temp = temp.next

temp = n1

a = True
prev = n1

if n1.data == 30:
    temp.next = None
    a = False

if a == True:
    while temp is not None:
        if temp.data == 30:
            prev.next = temp.next
            temp.next = None
            break
        prev = temp
        temp = temp.next

temp = n1
while temp is not None:
    print(temp.data)
    temp = temp.next