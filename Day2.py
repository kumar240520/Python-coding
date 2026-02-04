Age=int(input("enter your age"))

if(Age<13):
    print("You are a Child")

elif(Age<18):
    print("You are a teenager")

elif(Age>18):
    print("You are a adult")

else:print("Error occured")


username=input("enter your user name")
password=input("enter your password")

print("data saved sucessfully")

consent=input("do you want to login Y/N")

if(consent=="Y"):
    username1=input("enter your user name")
    password1=input("enter your password")
    if(username1==username and password1==password):
     print("Login sucessfully")
    else:
       if(username1!=username):
          print("wrong username")
       else:
          print("wrong password")


elif(consent=="N"):
   print("Thank you for registering")

else:("error occured")



number=int(input("enter the number"))

if(number%2==0):
   print("Number is Even")
else:
   print("Number is Odd")

i=10
while(i>=1):
   print(i)
   i-=1

i=int(input("enter you number"))

j=1
while(j<=10):
   mul=i*j
   print(mul)
   j+=1

word="Artificial intelligence"

count=0

# to count the no of vowel's 

for i in word :
   if(i=='i' or i=='a'or i=='o' or i=='e' or i=='u'):
      count+= 1
  

print("count of the vowels in word =", count)


num = int(input("enter the number"))
sum=0
for i in range(0,num+1,1):
   sum+=i

print(sum)   

num1 = int(input("enter the number"))
num2 = int(input("enter the number"))
num3 = int(input("enter the number"))

def avg(num1,num2,num3):
   avg= num1+num2+num3
   return avg/3



print(avg(num1,num2,num3))


num = int(input("enter the number"))

def factorial(num):
    for i in range(1,num,1):
        num=num*i

    return num
        

print(factorial(num))



for i in range(1,100,1):
    if (i%3==0):
        print(i)
    continue

res = input("enter your number or quit")

def printt(res):
    while():
        print(printt(res))

        if res==quit:
            print("you have quitted")
            break


    