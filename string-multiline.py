d="""   hi this is Spidey,
      i am of age 21,
      trying to learn and i am currently pursuing Btech"""

print(d[0:5])

print(d.upper())

print(d.strip())#removes blank spaces from the string


a="Hello"
b="\"Spidey\"!!!"
c=a+" "+b
print(c)


x=d.count("am")
print(x)


m=d.encode("utf-8")
print(m)

l=m.decode()
print(l)