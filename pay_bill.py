import random
names=input("enter names :")
names=names.split()
l=len(names)
r=random.randint(0,l)
print(names[r],"pays bill")