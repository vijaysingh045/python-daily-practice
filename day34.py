p=0
n=0
z=0
list=[-1,-2,3,5,0,7,9,0,0,-5,0,-8,-5,4,6,7,0,0]
for i in list:
    if i>0:
        p=p+1
    elif i<0:
        n=n+1
    else:
        z=z+1

print("Positive numbers count: ",p)
print("Negative numbers count: ",n)
print("Zero numbers count: ",z)

 
