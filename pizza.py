pizza=input("enter size of ur pizza(small/medium/big:)")
if pizza =="small":
    bill=100
elif pizza == "medium":
    bill=200
else:
    bill=300
p=input("do u want pepporoni[y/n]?")
if p=="y" and pizza=="small":
    bill=bill+30
elif p=="n":
    bill=bill
else:
    bill=bill+50
ch=input("do u want extra cheese[y/n]?")
if ch=="y":
    print("your bill is",bill+20 )
else:
    print("your bill is",bill)

