list=[1,2,3,4]

squares=[]

for i in list:
    squares.append(i*i)

print(squares)

print([i*i for i in list])