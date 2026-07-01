# q1- create
integers= [4,8,3,6,1,6,1]
print(integers)
print(integers[0])
print(integers[1])
print(integers[2])
print(integers[3])
print(integers[4])

# q2- append
integers.append(10)
print(integers)

# q3- reverse
integers.reverse()
print(integers)

# q4- occurences
find= int(input())
count=0
for num in integers:
    if num==find:
        count+=1
print(count)

#q5- append at front 
list2= []
for num in reversed(integers):
    list2.insert(0, num)
print(list2)

# q6- insert before second
integers.insert(1, 45)
print(integers)

# q7- remove from index
index= int(input())
integers.pop(index)
print(integers)

integers.remove(1)
print(integers)