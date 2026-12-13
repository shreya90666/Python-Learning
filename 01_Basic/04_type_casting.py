#Question 1: Basic calculator
#Take two integers as input from the user and print their sum, difference and product using f-strings.
a=int(input('Enter first number : '))
b=int(input("Enter second number :"))
print(f"Sum :{a + b}")
print(f"Difference :{a - b}")
print(f"Product :{a * b}")

#Question 2: Temperature converter
#Take temperature in Celsius as a decimal input and convert it into Fahrenheit.
#Formula:
#F=(C\times 9/5)+32
#Display the result up to two decimal places.
c= float(input("Enter the temperature in Celsius : "))
F= ((c* 9)/5)+32
print(f"temperature in Fahrenheit: {F:.2f}")

#Question 3: Cloud cost calculator ☁️
#Take the hourly cost of a cloud server and the number of hours it runs as input.
#Calculate the total cost.
hourly_cost= float(input("Enter hourly cost : "))
running_hours= float(input("Enter running hours : "))
total_cloud_cost= hourly_cost * running_hours
print(f"Total cloud cost :{total_cloud_cost:.2f}")

