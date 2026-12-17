#Question 1: Positive number
#Take an integer as input.
#Print "Positive number" only if the number is greater than zero.
number = int(input("Enter a number:"))
if number > 0:
    print('Positive number')

#Question 2: Even number
#Take an integer as input. Print "Even number" only if it is divisible by 2.
n2=int(input("Enter a number:"))
if n2 % 2 == 0:
    print('Even number')

#Question 3: Internship eligibility
#Take age and CGPA as input. 
#Print "Eligible for internship" only if age is at least 18 and CGPA is at least 7.5.
age=int(input("Enter your age:"))
cgpa=float(input("Enter your CGPA:"))
if age >= 18 and cgpa >= 7.5:
    print('Eligible for internship')

#Question 4: Cloud monitoring system
#Take CPU usage, RAM usage and disk usage percentages as input.
#Generate individual warnings whenever:
#CPU usage is at least 80%.
#RAM usage is at least 85%.
#Disk usage is at least 90%.
#Multiple warnings should be possible.
#Finally, always print "Monitoring completed".
#Use three independent if statements.
cpu_usage = float(input("Enter CPU usage percentage:"))
ram_usage = float(input("Enter RAM usage percentage:"))
disk_usage = float(input("Enter Disk usage percentage:"))
if cpu_usage >= 80:
    print('High CPU usage alert')
if ram_usage >= 85:    
    print('High RAM usage alert')
if disk_usage >= 90:
    print('High Disk usage alert')
print('Monitoring completed')    