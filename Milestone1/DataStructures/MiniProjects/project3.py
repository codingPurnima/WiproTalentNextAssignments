marks={
    "Krishna": [46, 67, 90],
    "Ajay": [67, 39, 68],
    "Mallika": [87, 60, 98]
}
name= input("Enter a name: ")
sum=0
length= len(marks[name])
for num in marks[name]:
    sum= sum+ num
average= sum/ length
print(average)