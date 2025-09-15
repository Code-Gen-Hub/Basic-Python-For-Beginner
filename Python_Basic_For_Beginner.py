# 1. print() function
print('Hello World')
print(20)
print("Hello I am Connie 123 <3")

# 2. Naming variable
# variable_name = value
Book = 'Harry Potter'
Book = 'Happy'
print(Book)

# 3. Data Types
# String
name = 'I am learning python 123 $%$%#'
# Integer - whole number
age = 10000
# Float - must have decimal place
price = 19.9 # 19.0
# Boolean
is_student = False

# 4. input() function
# myname = input('Please enter your name: ')
# print(myname)

# Arithmetic Operators
# 1. Addition
print(10 + 5)
# 2. Minus
print(10 - 5)
# 3. Multiplication
print(10 * 5)
# 4. Division
print(10 / 5)
# 5. Floor Division - integer
print(10 // 5)

# Comparison Operators
print(10 == 11) # equal to
print(10 != 11) # not equal to
print(10 >= 10) # greater than
print(10 <= 11) # less than

# Conditional Statement
weather = 'cloudy'
if weather == 'rainy': # 'rainy' == 'rainy' -> True
  print('Go Shopping Mall')
elif weather == 'cloudy':
  print('picnic')
else:
  print('hiking')

# BMI Calculators

# Define variable and value
# what user input is always string
name = input('Enter Your Name: ')
weight = float(input('Enter Your Weight(kg): ')) # float('50') -> 50.0
height = float(input('Enter Your Height(m): ')) # float('1.6') -> 1.6

# Calculation
bmi_result = weight / (height * height) # weight / (height ** 2)

# Print bmi result
print(round(bmi_result, 2))

# Set condition show bmi status
if bmi_result < 18.5:
  print('You are underweight!')
elif 18.5 <= bmi_result <= 24.99: # between comparison
  print('You are normal weight!')
elif 25 <= bmi_result <= 29.99:
  print('You are overweight!')
else:
  print('You are obese!')
