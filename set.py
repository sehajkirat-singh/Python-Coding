thisset ={"apple","orange","guavava",False,1,2}

print(thisset)

print(len(thisset))

for x in thisset:
    print(x)

print( "banana" in thisset)

print( not "banana" in thisset)

thisset.add("banana")

thisset.add("orange")

print(thisset)


whichset={1,2,3,4,45}

thisset.update(whichset)

thisset.remove("banana")

print(thisset)

#frozenset

x=frozenset({"Sehaj",101,"Btech"})
print(x)


print(thisset.difference(whichset))

print(thisset.symmetric_difference(whichset))

print(thisset.issubset(whichset))

print(thisset.issuperset(whichset))