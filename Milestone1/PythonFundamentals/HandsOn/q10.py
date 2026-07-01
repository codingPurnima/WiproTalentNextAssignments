n1= int(input())
n2= n1
rev=0
while(n1>0):
    last= n1%10
    rev= rev*10+ last
    n1= int(n1/10)
print(n2==rev)