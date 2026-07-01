n1= int(input())
isPrime= True
for i in range(2, int(n1/2)):
    if(n1%i==0):
        isPrime= False
        break
if(isPrime):
    print("Prime")
else:
    print("Not Prime")