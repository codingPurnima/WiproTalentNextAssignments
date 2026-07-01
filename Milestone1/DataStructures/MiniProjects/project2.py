scores=[2,3,6,6,5]
scores.sort()
length= int(len(scores))
if(scores[length-2]== scores[length-1]):
    print(scores[length-3])
else:
    print(scores[length-2])