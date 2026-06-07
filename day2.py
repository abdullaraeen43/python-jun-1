# if else conditions

if (3!=9):
    print("print if condition only.")
else:
    print("print only else condition.")

if True:
    print("print only if condition.")

print("this is outside the code.")


marks = 62
if(marks>80 and marks<90):
    print("first devision.")

elif(marks>60 and marks<70):
    print("second devision.")

elif(marks>50 and marks<60):
    print("third devision.")

else:
    print("fail")



if (1==1):
    print("if condition.")
elif(2==2):
    print("elif condition.")
else:
    print("else condition.")

#nested if condition : condition vitra condition hunu

marks = 88
if(marks>80 and marks<90):
    print("first devision.")
    if marks == 90:
        print("lucky")
    elif marks == 100:
        print("excellent")    

elif(marks>60 and marks<70):
    print("second devision.")

elif(marks>50 and marks<60):
    print("third devision.")

else:
    print("fail")


print("practice question")

purchase =20
coupan = True
member = True

if(member):
    print("he is permanent member of Roman Nepali.")
    if(coupan):
        if(purchase>100):
            print("get 20% discount.")

    else:
        if(purchase>100):
            if(coupan):
                print("get 5% discount.")

else:
    print("no discount.")

#single line or shortcut code

gender = "M"
data = "Male" if gender == "M" else "Female"
print(data)

a,b,c = 1,10,6
print(a)
print(b)
print(c)

data = "BroadWay"
print(data.upper())
print(data.lower())
print(data.title())

#all data is numeric , character or not

data = "1234"
print(data.isdigit())

data = "hello"
print(data.isdigit())