list1=[]
print("Enter 5 numbers for the list1:")
for i in range(5):
    list1.append(int(input()))
list2=[]
l=len(list1)
l-=1
while(l>=0):
    list2.append(list1[l])
    l-=1
print("The given list is:",list1)
print("The reversed list is:",list2)