#Question 1: Time converter
#Take the total number of seconds as input and
#convert it into hours, minutes and remaining seconds.
#Expected output:
#Enter seconds: 3675
#Hours: 1
#Minutes: 1
#Seconds: 15
from os import name


total_seconds=int(input("Enter total number of seconds : "))
hours = total_seconds//3600
remaining_seconds=total_seconds%3600
minutes=remaining_seconds//60
seconds=remaining_seconds%60
print("Hours:", hours)
print("Minutes:", minutes)
print("Seconds:", seconds)

#Question 2: Cloud server capacity ☁️
#A company has 8 servers. Each server can handle 250 users.
#Take the number of servers, capacity per server and current number of users as input.
#Calculate the total capacity, remaining capacity and utilization percentage.
servers = int(input("Enter servers: "))
capacity_per_server= int(input("Enter capacity per server: ")) 
current_users= int(input("Enter current users: "))
Total_capacity= capacity_per_server * servers
Remaining_capacity= Total_capacity - current_users
Utilization = (current_users / Total_capacity) * 100
print("Total capacity:", Total_capacity)                
print("Remaining capacity:", Remaining_capacity)
print("Utilization:", Utilization, "%")

#Question 3: Scholarship eligibility checker 🎓
#Take age and CGPA as input.
#Check whether a student is eligible for a hypothetical internship based on these conditions:
#Age must be at least 18.
#CGPA must be at least 7.5.
age=int(input("Enter age: "))
cgpa=float(input("Enter CGPA: ")) 
print("Eligible for scholarship :",age>=18 and cgpa>8.0)

#Question 4: Cloud security access checker ☁️
#Take the following inputs as integers (1 for yes, 0 for no):
 #Is the user an administrator?
 #Is the password correct?
 #Is the account locked?
#Access should be granted only
#when the user is an administrator,
#the password is correct and the account is not locked.
is_admin = bool(int(input("Administrator (1/0): ")))
password_correct = bool(int(input("Correct password (1/0): ")))
account_locked = bool(int(input("Account locked (1/0): ")))
print("Access granted:",
      is_admin and password_correct and not account_locked)

#Question 5: Cloud service checker
#Create the following list:
#Take a service name as input and check whether
#it exists in the list using a membership operator.
services = ["EC2", "S3", "IAM", "VPC"]
present_services=input("Enter the service you want to check : ").uppe
print("Service present :", present_services in services)