find=34
list=[44,56,78,90,98,76,54,34,23,32]
l=len(list)
for i in range(0,l):
    if list[i]==find:
        print("Element found on index No: ",i)
        break        
else:
    print("Element not Found!")
        
