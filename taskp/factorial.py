num=int(input("enter number :"))
fact=1
for i in range(1,num+1):
    if num==0:
        print("factorial is zero")
    else:
        fact=fact*i
        print("factorial:",fact)