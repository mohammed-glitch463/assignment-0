# 1) Determine whether a value is positive, negative, or zero:
n1 = float(input("Enter any number: "))
if n1 > 0:
    print("Positive")
elif n1 < 0:
    print("Negative")
else:
    print("Zero")

print("-" * 30)

# 2) Calculate the Average of 3 Values:
num1 = float(input("Enter value1: "))
num2 = float(input("Enter value2: "))
num3 = float(input("Enter value3: "))
average = (num1 + num2 + num3) / 3
print("Average:", average)

print("-" * 30)

# 3) Determine whether a person is an Adult or Not:
age_person = int(input("Enter age: "))
if age_person >= 18:
    print("Adult")
else:
    print("not adult")

print("-" * 30)

# 4) Calculate a Simple Discount:
price = float(input("Enter price: "))
if price >= 100000:
    discount = price * 0.10
else:
    discount = 0
total_payment = price - discount
print("Total Payment:", total_payment)

print("-" * 30)

# 5) Determine the Largest of 2 Numbers:
num1 = float(input("Enter number1: "))
num2 = float(input("Enter number2: "))
if num1 > num2:
    print("Largest number is:", n1)
elif num2 > num1:
    print("Largest number is:", n2)
else:
    print("Both numbers are equal")