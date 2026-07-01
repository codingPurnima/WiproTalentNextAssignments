miles= int(input("How far would you like to travel in miles? "))
mode=""
if(miles<3):
    mode= "Bicycle"
elif(miles<300):
    mode= "Motor-Cycle"
else:
    mode= "Super-Car"
print("I suggest", mode, "to your destination")