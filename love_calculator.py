name1=input("enter person 1 name:")
name2=input("enter person 2 name:")
f=name1+name2
f=f.lower()
t=f.count('t')
r=f.count('r')
u=f.count('u')
e=f.count('e')
l=f.count('l')
o=f.count('o')
v=f.count('v')
first=t+r+u+e
second=l+o+v+e
score=str(first)+str(second)
print("your love score is ",score)
if int(score)>70:
    print("best partners")
elif 40<int(score)<70:
    print("good partners")
else:
    print("score doesn't decides ur love ")