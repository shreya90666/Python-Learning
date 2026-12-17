#Question 1: Number classification
#Take an integer as input.
#First, check whether it is positive. If it is positive, 
#check whether it is even or odd.
#Otherwise, print "Number is not positive".
n = int(input("Enter a number: "))
if n > 0:
    if(n % 2 == 0):
        print(f"{n} is a positive even number.")
    else:
        print(f"{n} is a positive odd number.")
else:
    print(f"{n} is not a positive number.")

#Question 2: ATM withdrawal
#Take the account balance and withdrawal amount as input.
#First, check whether the withdrawal amount is positive.
#If it is positive, check whether sufficient balance is available.
#Display the remaining balance after a
#successful withdrawal or the appropriate error message.
account_balance = int(input("Enter account balance: "))
withdrawal_amount = int(input("Enter withdrawal amount: "))
if withdrawal_amount > 0:
    if withdrawal_amount <= account_balance:
        account_balance -= withdrawal_amount
        print(f"Withdrawal successful. New balance: {account_balance}")
    else:
        print("Insufficient funds.")
else:
    print("Invalid withdrawal amount.")

#Question 3: Cloud server diagnosis
#Take server status (online/offline), CPU usage and RAM usage as input.
#If the server is online:
#If CPU usage is at least 80%, print "High CPU usage".
#If RAM usage is at least 85%, print "High RAM usage".
#If both are below their thresholds, print "Server healthy".
#Otherwise, print "Critical: Server offline".
#Multiple warnings should be possible.    
server_status = input("Enter server status (online/offline): ").strip().lower()
if server_status == "online":
    cpu_usage = int(input("Enter CPU usage (%): "))
    ram_usage = int(input("Enter RAM usage (%): "))
    if cpu_usage >= 80:
        print("High CPU usage")
    if ram_usage >= 85:
        print("High RAM usage")
    if cpu_usage < 80 and ram_usage < 85:
        print("Server healthy")
elif server_status == "offline":
    print("Critical: Server offline") 
else:
    print("Invalid server status")    