#Question 1: Even or odd
#Take an integer as input and determine whether it is even or odd.
n1= int(input("Enter a number:"))
if n1 % 2 == 0:
    print('Even number')
else:
    print('Odd number')    


#Question 2: Largest of two numbers
#Take two numbers as input and print the larger value using if-else.
#If they are equal, printing either value is acceptable for now.
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if a == b:
    print("Both numbers are equal")
else:
    if a > b:
        print(f"Largest number: {a}")
    else:
        print(f"Largest number: {b}")

#Question 3: Leap year checker
#Take a year as input and determine whether it is a leap year.
#A year is a leap year when:
# It is divisible by 400, OR
# It is divisible by 4 but not divisible by 100.
#Use logical operators with if-else.
#Test with 2000, 1900, 2024 and 2025.
year= int(input("Enter year:"))
if year % 4 == 0:
    if year % 100 == 0:
        if year % 400 == 0:
            print(year, "is a leap year")
        else:
            print(year, "is not a leap year")
    else:
        print(year, "is a leap year")      

#Question 4: Cloud server scaling ☁️
#Take the number of servers, capacity per server and current users as input.
#Calculate total capacity and utilization percentage.
#If utilization is at least 80%, 
#recommend adding one server and display the new server count and capacity.
#Otherwise, display that the current infrastructure is sufficient.
#Assume positive server counts and capacities.
servers= int(input("Enter servers: "))
capacity= int(input("Enter capacity per server: "))
users= int(input("Enter current users: "))
total_capacity= servers * capacity
utilization_percentage= (users / total_capacity) * 100
if(utilization_percentage >= 80):
    print("Recommendation: Scale up the infrastructure")
    new_servers= servers + 1
    new_total_capacity=  new_servers * capacity
    print("New servers:", new_servers)
    print("New total capacity:", new_total_capacity)
else:
    print("The current infrastructure is sufficient")