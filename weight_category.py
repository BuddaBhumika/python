w=int(input("enter ur weight in kg:"))
h=float(input("enter ur height in meters:"))
bmi=w/(h**2)
print("bmi=",bmi)
if bmi<18.5:
    print("under weight")
elif 24.5>bmi>18.5:
    print("normal weight")
else:
    print("over weight")