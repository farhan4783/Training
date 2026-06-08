print("Enter 2 numbers")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
sum = a + b

print(sum)


x = int(input("enter your no.:"))

if x % 2 == 0 and x % 5 == 0:
    print("divisible by 2 and 5")


# write a program to find largest no. between 3 numbers

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))     
c = int(input("Enter third number: "))

if a > b and a > c:
    print("largest number is:", a)
elif b > a and b > c:
    print("largest number is:", b)
else:
    print("largest number is:", c)        





print("table of 2")
for i in range(1, 11):
    print("2 x", i, "=", 2 * i)




#secound

for i in range(2, 21, 2):
    print(i)



for i in range(1, 101):
    if i % 2 == 0 and i % 5 == 0:
        print(i , end=" ")







x=int(input("enter your number:"))

sum = 0

while x > 0:
    temp = x % 10
    
    x = x // 10
    sum = sum + temp

print("Sum of digits:", sum)



# neurology numbers 

day=  int(input("enter your date of birth date:"))
month= int(input("enter your date of birth month:"))
year= int(input("enter your date of birth year:"))

x= day + month + year


sum = 0

while x > 0:
    temp = x % 10
    
    x = x // 10
    sum = sum + temp


if sum > 9:
    sum = (sum % 10) + (sum // 10)


print(sum)

if sum == 1:
    print("Your birth number is 1, you are good")
elif sum == 2:
    print("Your birth number is 2, you are lucky")
elif sum == 3:
    print("Your birth number is 3, you are charming")
elif sum == 4:
    print("Your birth number is 4, you are hardworking")
elif sum == 5:
    print("Your birth number is 5, you are adventurous")   
elif sum == 6:
    print("Your birth number is 6, you are responsible")
elif sum == 7:
    print("Your birth number is 7, you are intelligent")
elif sum == 8:
    print("Your birth number is 8, you are ambitious")
elif sum == 9:
    print("Your birth number is 9, you are compassionate")

