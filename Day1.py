#my Program

name="Hitesh Kumar" #variable
age=22
Location="Indore"


print(name)#string
Age=age-20

#Airthmetic Operators
a=80
b=5

print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b)#modulo
print(a**b)#power


if(Age==2 and age==23):{
    print(age)
}
a+=10
print(a)


print("hello \n world") #next line

A=str(input("enter the value of A"))

B=float(input("enter the value of B"))

print(A,B)

sum=(A+B)
Difference=A-B
Product=A*B
Division=A/B


print("sum of A and B is : ",sum)
print("product of A and B is : ",Product)
print("Difference of A and B is : ",Difference)
print("Division of A and B is : ",Division)

# print("Hello Hitesh , You are 22 Years old")

print(int(A),float(A),str(A))

x=(10+3*2**2)
print(x)

A=float(input("enter the value of A "))
C=A

B=float(input("enter the value of B "))

swap=str(input("Should we Swap "))

if(swap=="Y"):
    A=B
    print("Value of A ",A)
    B=C
    print("Value of B ",B)
else:
     print("Value of A ",A)
     print("Value of B ",B)


Temp=float(input("enter the temprature in celsius "))

temp_Far=(Temp*(9/5))+32

print(temp_Far)

rad=float(input("enter the radius of the circle "))
pi=3.14

area=pi*rad**2

print(area)

Principle=float(input("enter the principle amount"))
Rate=float(input("enter rate of intrest "))
Time=float(input("enter time of deposit"))

simple_intrest=(Principle*Rate*Time)/100

print(simple_intrest)

Dec=float(input("enter the number "))
integer=int(Dec)

Decimal=Dec-integer

print("integer part",integer)
print("Fraction Part",round(Decimal,2))