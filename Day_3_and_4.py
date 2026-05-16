#level 1
num1 = int(input("enter a number: "))
num2 = int(input("enter another number: "))
total = num1 + num2
difference = num1 - num2
product = num1 * num2
division = num1 / num2
floor_division = num1 // num2
modulus = num1 % num2
power = num1 ** num2
print(f"Total          : {total}")
print(f"Difference     : {difference}")
print(f"Product        : {product}")
print(f"Division       : {division:.2f}")
print(f"Floor Division : {floor_division}")
print(f"Modulus        : {modulus}")
print(f"Power          : {power}")

#question 2
sentence = input("write a sentence: ")
print(sentence.upper())
print(sentence.lower())
print(sentence.count("a"))
print(sentence.replace(" ","_"))

#level 2
number = int(input("enter a number: "))

print("Even" if number % 2 == 0 else "Odd")
print("Divisible by 5" if number % 5 == 0 else "Not divisible by 5")

#question 4
full_name = input("enter your full name: ")
first_name, last_name = full_name.split()
print(f"First Name: {first_name}")
print(f"Last Name : {last_name}")
total_characters = len(full_name.replace(" ", ""))
print(f"Total Characters (excluding spaces): {total_characters}")

#level 3
#question 6
word = input("enter a word: ")
print(word[ :3])
print(word[-3:])
print(word[::-1])
print(word[::2])
print("python" in word.lower())

#level 4
#question 7
student_name = input("enter your name: ")
telugu_marks = float(input("enter your telugu marks: "))
english_marks = float(input("enter your english marks: "))
maths_marks = float(input("enter your maths marks: "))
hindi_marks = float(input("enter your hindi marks: "))
science_marks = float(input("enter your science marks: "))
total_marks = 500.00
obtained_marks = telugu_marks + english_marks + maths_marks + hindi_marks + science_marks
percentage = (obtained_marks / total_marks) * 100
print("         ------- FULL RESULT -------         ")
print(f"Student Name           : {student_name}")
print(f"obtained_telugu_marks  : {telugu_marks  :.2f}")
print(f"obtained_english_marks : {english_marks :.2f}")
print(f"obtained_maths_marks   : {maths_marks   :.2f}")
print(f"obtained_hindi_marks   : {hindi_marks   :.2f}")
print(f"obtained_science_marks : {science_marks :.2f}")
print(f"total_obtained_marks   : {obtained_marks:.2f}")
print(f"total percentage obtained by student : {percentage:.2f}%")
print("BETTER LUCK NEXT TIME" if percentage < 60 else "CONGRATS! YOU PASSED")
print("Grade_secured : S" if percentage >= 90 else "Grade_secured : A" if percentage >= 80 else "Grade_secured : B" if percentage >= 70 else "Grade_secured : C" if percentage >= 60 else "Grade_secured : F")

#QUESTION 8
sentence = input("enter a sentence : ")
print(sentence.split().count(""))
print(len(sentence.replace(" ", "")))
print("PALINDROME" if sentence== sentence[::-1] else "NOT A PALINDROME")
print(len(sentence.split()))


