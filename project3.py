def add(a,b):
    return a+b

def subt(a,b):
    return a-b


def multi(a,b):
    return a*b


def div(a,b):
    return a/b


num1 = float(input("enter first number"))
num2 = float(input("enter second number"))


print("1.add")
print("2.sub")
print("3.multi")
print("4.div")

choise = int(input("choise the method number"))

if choise == 1:
    print("answer=",add(num1,num2))

elif choise == 2:
 print("answer=",subt(num1,num2))


elif  choise == 3:
 print("answer=",multi(num1,num2))


elif  choise == 4:
 print("answer=",div(num1,num2))

else:
   print("invalid number") 