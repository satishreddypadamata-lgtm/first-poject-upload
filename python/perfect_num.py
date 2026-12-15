n=int(input("enter a number"))
sum=0
for x in range(1,n+1):
    if n%x==0:
        sum=sum+x
        if sum == n:
            print(sum)
            