#level 1
#question 1
fav_movies = ['Man','Fly','Die','Never','Noise']
print(f"first , middle , last movies : {fav_movies[::2]}")
print(f"count of movies              : {len(fav_movies)}")
 
 #question 2
 # 
numbers = [2,6,9,4,7]
print(f"reverse order      : {numbers[::-1]}")
print(f"sorted order       : {sorted(numbers)}")
print(f"total of numbers   : {sum(numbers)}")
print(f"average of numbers : {sum(numbers)/len(numbers)}")

#level 2
#question 3
user_numbers = []
number = []
for i in range(5):
    num = int(input("Enter a number: "))
    user_numbers.append(num)
    if num > 10:
        number.append(num)
print(f"User numbers: {user_numbers}")
print(f"Numbers greater than 10: {number}")

#question 4
matrix = [
    [1,3,9],
    [2,4,8],
    [5,6,0]
]
for i in range(3):
    row_sum = 0
    for j in range(3):
        row_sum += matrix[i][j]
    print(f"Sum of row {i+1}: {row_sum}")
for j in range(3):
    col_sum = 0
    for i in range(3):
        col_sum += matrix[i][j]
    print(f"Sum of column {j+1}: {col_sum}")
    
diagonal_sum = 0
for i in range(3):
    diagonal_sum +=matrix[i][i]
print(f"Sum of diagonal: {diagonal_sum}")

#level 3
#question 6
count = 0
numbers = []
while count <10:
    num = int(input("Enter a number: "))
    numbers.append(num)
    count +=1
print(f"Numbers entered        : {numbers}")
squares = [num**2 for num in numbers]
print(f"Squares of the numbers : {squares}")
evens = [num for num in numbers if num % 2 == 0]
print(f"Even numbers           : {evens}")
greater_than_50 = [num for num in numbers if num > 50]
print(f"Numbers greater than 50: {greater_than_50}") 

#level 4
#question 7
sentence = input("Enter a sentence: ")
words = sentence.split()
longest = words[0]
shortest = words[0]
for word in words:
    if len(word) > len(longest):
        longest = word
    if len(word) < len(shortest):
        shortest = word
        
print(f"Longest word: {longest}")
print(f"Shortest word: {shortest}")

unique_words = []
for word in words:
    found = False
    for unique in unique_words:
        if word == unique:
            found = True
            break
    if not found:
        unique_words.append(word)

print(f"Unique words: {unique_words}")

for word in words:
    if len(word) > 4:
        print(f"Word with more than 4 characters: {word}") 
        
#question 8
students = [
    ["Najeer", 85, 90, 78],
    ["Ravi",   92, 88, 95],
    ["John",   30, 45, 28],
    ["Priya",  76, 82, 91],
    ["Ali",    65, 70, 68]
]
print("=" * 45)
print(f"{'STUDENT RESULT CARD':^45}")
print("=" * 45)

topper_name = ''
topper_avg = 0
failed = []
for student in students:
    name= student[0]
    marks = student[1:]
    total = sum(marks)
    avg = total / len(marks)
    
    if avg > topper_avg:
        topper_avg = avg
        topper_name = name
    if any(m < 35 for m in marks):
        failed.append(name)
    grade = 'A' if avg >= 90 else 'B' if avg >= 80 else 'C' if avg >= 70 else 'D' if avg >= 60 else 'F'
    
    print(f"\nStudent  : {name}")
    print(f"Marks    : {marks}")
    print(f"Total    : {total}/300")
    print(f"Average  : {avg:.2f}")
    print(f"Grade    : {grade}")
    print(f"Status   : {'PASS' if all(m>=35 for m in marks) else 'FAIL'}")
    print("-" * 45)

print(f"\nTopper        : {topper_name} ({topper_avg:.2f} avg)")
print(f"Failed students: {failed if failed else 'None'}")