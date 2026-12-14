n=int(input("Enter a number:"))
n1=n
sum=0
while n>0:
    r=n%10
    print(r)
    sum+=r**3
    n=n//10
if sum==n1:
    print("The number is an armstrong number.")
else:
    print("The number isn't an armstrong number.")