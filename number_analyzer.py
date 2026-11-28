number1 = int(input("Enter the first number:"))
number2 = int(input("Enter the second number:"))
number3 = int(input("Enter the third number:"))
number4 = int(input("Enter the fourth number:"))
number5 = int(input("Enter the fifth number:"))
numbers = (number1, number2, number3, number4, number5)

Number_of_zeros = 0
Number_of_positive = 0
Number_of_negative = 0
for number in numbers :
    if number == 0:
        Number_of_zeros = Number_of_zeros + 1
    elif number > 0:
        Number_of_positive = Number_of_positive + 1
    else:
        Number_of_negative = Number_of_negative + 1
total_of_numbers = sum(numbers)
print(total_of_numbers)
print(Number_of_zeros)
print(Number_of_positive)
print(Number_of_negative)   