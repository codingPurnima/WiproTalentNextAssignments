n1= int(input())
rev=0
while(n1>0):
    last= n1%10
    rev= rev*10+ last
    n1= int(n1/10)
print(rev)