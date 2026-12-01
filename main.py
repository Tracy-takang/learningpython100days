# This is input function snd display input name
print("Hello" + input("what is your name?"))

# my challenge here was knowing where to put inverted commas
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

#creating a variable for two digit numbers
two_digit_number = input("enter two digit number")
print(two_digit_number)
print(type(two_digit_number))
print(2**2)
#BMI calculation
height = (input( "Enter height in m: "))
weight =  (input( "Enter weight in kg: "))
print(height)
print(weight)
bmi = int (weight) / float(height)**2
print_bmi_int = int(bmi)
print(print_bmi_int)
number = (input("enter a number"))
integer_number = int(number)
print(integer_number)
if integer_number % 2 == 0:
    print(" this number is even")
else :
    print(" this number is odd")
print("smart student")