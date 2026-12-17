#Question 1: Even or odd
#Take an integer as input and determine whether it is even or odd using a conditional expression.
n = int(input("Enter a number: "))
result = "Even" if n % 2 == 0 else "Odd"
print(f"{n} is a {result} number.")

#Question 2: Absolute value
#Take an integer as input and calculate its absolute value using a conditional expression.
#Do not use the built-in abs() function.
a = int(input("Enter a number: "))
absolute_value = a if a >= 0 else -a 
print(f"The absolute value of {a} is {absolute_value}.")

#Question 3: Internship eligibility
#Take age and CGPA as input.
#A student is eligible when age is at least 18 and CGPA is at least 7.5.
#Store either "Eligible" or "Not eligible" in a variable using a conditional expression.
age = int(input("Enter your age: "))
cgpa = float(input("Enter your CGPA: "))
check = "Eligible " if age >= 18 and cgpa >= 7.5 else "Not eligible"
print(f"You are {check}")

#Question 4: Cloud budget monitoring ☁️
#Take monthly budget and monthly expenses as input.
#Using conditional expressions, display the budget status and the remaining budget or extra expense as a positive amount.
monthly_budget = float(input("Enter your monthly budget: "))
monthly_expense = float(input("Enter your monthly expense: "))
check_budget = "Budget Exceeded" if monthly_expense > monthly_budget else "Within Budget"
check_amount = monthly_budget - monthly_expense
check_label = f"Remaining budget: Rs. {check_amount:.2f}" if check_amount >= 0 else f"Extra expense: Rs. {-check_amount:.2f}"
print(f"Status: {check_budget}")
print(check_label)
