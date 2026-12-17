#Question 1: Largest of three numbers
#Take three integers as input and find the largest number
#using if-elif-else and logical operators.
#If all three numbers are equal, display "All numbers are equal".
#Do not use max().

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a == b == c:
    print("All numbers are equal")

elif a >= b and a >= c:
    print(f"Largest number: {a}")

elif b >= a and b >= c:
    print(f"Largest number: {b}")

else:
    print(f"Largest number: {c}")
## BE AWARE OF EDGE CASES     

#Question 2: Electricity bill calculator
#Take the number of electricity units consumed as input.
#Units consumed	Rate per unit
#0–100	₹5
#101–200	₹7
#201–300	₹10
#Above 300	₹12
#Calculate the total bill by multiplying all consumed units by 
# the applicable rate. Assume non-negative integer input and a flat rate,
#  not progressive slabs.
units_consumed = int(input("Enter units consumed: "))

if units_consumed <= 100:
    bill_amount = units_consumed * 5

elif units_consumed <= 200:
    bill_amount = units_consumed * 7

elif units_consumed <= 300:
    bill_amount = units_consumed * 10

else:
    bill_amount = units_consumed * 12

print(f"Total bill: Rs. {bill_amount:.2f}")

#Question 3: Basic calculator
#Take two numbers and an operator as input.
#Support the following operations: +, -, *, /, %, **.
#If the operator is unsupported, print "Invalid operator".
#Assume the second number is nonzero for division and modulus.
x = int(input("Enter a number: "))
y = int(input("Enter second number: "))
operator = input("Enter an operator (+, -, *, /, %,**): ").strip
if operator == "+":
    print(x + y)
elif operator == "-":
    print(x - y)
elif operator == "*":
    print(x * y)
elif operator == "/":   
    print(x / y)
elif operator == "%":
    print(x % y)
elif operator == "**":
    print(x ** y)
else:
    print("Invalid operator")                    


number_of_servers = int(input("Enter the number of servers: "))
capacity_per_server = int(input("Enter the capacity per server: "))
current_users = int(input("Enter the current number of users: "))
utilization = (current_users / (number_of_servers * capacity_per_server))* 100 
print(f"Current utilization is: {utilization:.2f}%")
if utilization > 100 :
    print("Recommendation: Critical: Add servers immediately")
elif utilization >= 80:
    print("Recommendation: Scale up") 
elif utilization >= 40:
    print("Recommendation: Maintain infrastructure")     
else:
    print("Recommendation: Consider scaling down")     