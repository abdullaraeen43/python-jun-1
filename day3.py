#list

a = [1,2,3,42,33,1,1,22,34]
print(type(a))
print(a)

b = []
print(type(b))

c = ["hello","test","name"]
print(type(c))
print(c)

print(c[0])
print(c[-1])
print(c[-3])

#mix data

d = [1,2,"data",None,1.0,True,"mango",4]
print(d)
print(type(d))

#slicing
print(d[0:5])
print(d[:3])
print(d[1:])
print(d[:])

# methods of adding data in list

#append
data = [1,2,44,52,2]
data.append(1)
data.append(True)
data.append("hello")
print(data)

#insert
data = [1,23,44,2,4,2,3]
data.insert(0,"hello")
data.insert(10,"md")
print(data)

#extend
a = [1,2,3,4,5]
b = [6,7,8,9]
b.extend(a)

print(b)

#concate (+)
a = [1,2,3,4,5]
b = [6,7,8,9]
print(a+b)
print(b+a)
print(a,b)

# Remove techniques of list

#del
# data = [2,4,5,66,2,4,455,3,2]
# del data    #remove whole data
# print(data)

data = [2,4,5,66,2,4,455,3,2]
del data[2] #index size 2 data is remove
print(data)

#remove
data.remove(2)
data.remove(2)

#pop
data = [1,2,3,4,45,5,6,6,7,7]
last_data = data.pop()
data.pop(5)
print(data)

#clear
data = [1,2,3,4,45,5,6,6,7,7]
data.clear()
print(data)
