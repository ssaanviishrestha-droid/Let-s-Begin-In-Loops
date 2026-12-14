
n=int(input("Enter a number:"))
n1=n
sum=0
rev=0
while n>0:
    r=n%10
    sum+=r**3
    rev=rev*10+r
    n=n//10
while rev>0:
    r=rev%10
    print(r)
    rev=rev//10
if sum==n1:
    print("The number is an armstrong number.")
else:
    print("The number isn't an armstrong number.")
