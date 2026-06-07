#type casting or type conversion

a = "123"
print(type(a))

data = int(a)
print(type(data))
#print int data

b = 400
print(type(b))

meta = str(b)
print(type(meta))

# type validation 

c = 100.3
print(isinstance(c,int))

d= "hello"
print(isinstance(d,str))

#operators

a = 10
b = 2
print(a+b)
print(a-b)
print(a*b)
print(a/b)

# % //

print(a%b)
print(a//b)

# **
print(a**b)

#string 

a = "hello"
b = "world"

print(a+b)
print(a+" "+b)
print(a*10)

#comparison operators

a = 5
b = 7

print(a==b)
print(a!=b)
print(a>b)
print(b>a)
print(a>=b)
print(a<=b)


age = 20
citizen = True
print(age >= 18 and citizen)

is_weekend = False
is_holiday = True
print(is_weekend or is_holiday)

loggend_in =False
print(not loggend_in)
