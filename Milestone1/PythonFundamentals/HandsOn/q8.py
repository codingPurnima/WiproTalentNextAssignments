n1= int(input())
sum=0
while(n1>0):
    last= n1%10
    sum += last
    n1= int(n1/10)
print(sum)