#Conditionals demo
num = 10
'''
if num <= 10
    print(num)

print("outside")
'''
'''
if num < 10
    print("inside if-block")
else:
    print("else block")

if num > 10:
    print("inside if-block")
'''

#Grading system
score = int(input("Enter score: "))

if 100 >= score >= 70:
    print(f"The Corresponding Grade is : A")
elif 69.9 >= score >= 50:
    print(f"The Corresponding Grade is : B")
elif 49.9 >= score >= 40:
    print(f"The Corresponding Grade is : C")
elif 39.9 >= score >= 30:
    print(f"The Corresponding Grade is : D")
elif 0 <= score < 30:
    print(f"The Corresponding Grade is : F")
else:
    print(f"The inputed score is within an Invalid Range")

