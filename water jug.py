a_capacity=4
b_capacity=3
a=0
b=0
goal=2
print("intital state: a=",a,"b=",b)
while a!=goal:
    if a==0:
        a=a_capacity
    elif b!=b_capacity:
        transfer=min(a,b_capacity-b)
        a-=transfer
        b+=transfer
    else:
        b=0

    print("a=",a,"b=",b)
print("\ngoal achived! jug a has",a,"liters")