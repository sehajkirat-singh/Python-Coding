cars=["Etios","Baleno","Fortuner"]

trending=[]

for c in cars:
    if (c=="Etios") or (c=="Baleno"):
        trending.append(c)
print(trending)


car2=[]
for c in cars:
    if c=="Etios" or "Baleno":
        car2.append(c)
print(car2)


l=cars.copy()
print(l)


cars.extend(car2)

print(cars)

print(cars.index("Etios"))


cars.insert(1,"Scorpio")
print(cars)

cars.pop(2)
print(cars)


cars.reverse()
print(cars)

cars.sort()
print(cars)


#tuples 

car=("Etios",101,"Diesel")
print(car)