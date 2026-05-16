
#level 1
#question 1
age = int(input("Enter your age: "))
if age < 13 :
    print("child")
elif age >=13 and age <=17 :
    print("teenager")
elif age >17 and age <60 :
    print("adult")
else:
    print("senior")
    
#question 2
n = int(input("enter a number: "))
for i in range(1,11):
    print(f"{n} x {i} = {n*i}")
    

#level 2
#question 3
numbers = []
even = []
odd = []
for i in range(10):
    num = int(input("enter a number: "))
    numbers.append(num)

for num in numbers:
    if num % 2 == 0:
        even.append(num)
    if num % 2 != 0:
        odd.append(num)

print(f"total_sum of numbers  : {sum(numbers)}")
print(f"count of even numbers : {len(even)}")
print(f"count of odd numbers  : {len(odd)}")

#question 4

password = "python123"
attempts = 0

while attempts < 3:
    password_input = input("Enter the password: ")
    if password_input == password:
        print("access granted")
        break
    else:
        print("wrong password,try again")
        attempts += 1
else:
    print("account locked")
    
#level 3
#question 6
for i in range(1,6):
    for j in range(1,i+1):
        print('*',end = " ")
    print()
    
#level 4
#question 8
count = 0 
for num in range(2,101):
    is_prime = True
    for i in range(2,num):
        if num%i == 0:
            is_prime = False
            break
    if is_prime:
        print(f"{num} is a prime")
        count +=1
        
print(f"total prime numbers between 2 to 100 : {count}")

#question 7
numbers = []
while True:
    num = int(input("enter a number: "))
    if num == 0:
        break
    numbers.append(num)
    
print(f"total numbers entered  : {len(numbers)}")
print(f"sum of numbers entered : {sum(numbers)}")
print(f"largest number entered : {max(numbers)}")
print(f"smallest number entered: {min(numbers)}")
print(f"count of positive numbers: {len([n for n in numbers if n > 0])}")
print(f"count of negative numbers: {len([n for n in numbers if n < 0])}")
print(f"average of numbers entered: {sum(numbers)/len(numbers)}")

        