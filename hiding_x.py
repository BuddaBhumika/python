list=[[1,1,1], [1,1,1],[1,1,1]]
pos=input("enter the place to hide x in 3X3 matrix:")
row=pos[0]
col=pos[1]
list[int(row)-1][int(col)-1]="x"
print(f"{list[0]}\n{list[1]}\n{list[2]}")

