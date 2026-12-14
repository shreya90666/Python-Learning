#Problem statement
#Imagine you're a junior cloud engineer at a company.
#Your manager wants a program that calculates the company's server expenses, 
#resource utilization and whether additional servers are required.
#Instead of performing these calculations manually every day, 
#you'll create a Python program.

#Part A: Take user inputs
company_name = input("Enter company name : ")
number_of_servers = int(input("Enter number of servers : "))
hourly_cost_per_server = float(input("Enter hourly cost per server : "))
daily_running_hours = float(input("Enter daily running hours : "))
capacity_per_server = int(input("Enter capacity per server : "))
current_users = int(input("Enter current number of users : "))
monthly_budget = float(input("Enter monthly budget : "))
print("=" * 62)
print("CLOUD INFRASTRUCTURE REPORT".center(62))
print("=" * 62)
print("Company Name:", company_name)
print("Total Servers:", number_of_servers)
print()
print()


#Part B: Calculate the expenses
#Assume a month contains 30 days.
hourly_infrastructure_cost= number_of_servers * hourly_cost_per_server
daily_cost = hourly_infrastructure_cost * daily_running_hours
monthly_cost = daily_cost * 30
annual_estimated_cost = monthly_cost * 12
remaining_monthly_budget = monthly_budget - monthly_cost
print("---------- COST ANALYSIS ---------------")
print(f"Hourly cost: Rs. {hourly_infrastructure_cost:.2f}")
print(f"Daily cost: Rs. {daily_cost:.2f}")
print(f"Monthly cost: Rs. {monthly_cost:.2f}")
print(f"Annual estimate: Rs. {annual_estimated_cost:.2f}")
print(f"Remaining budget: Rs. {remaining_monthly_budget:.2f}")
print()
print()

#Part C: Calculate server capacity
total_capacity= number_of_servers * capacity_per_server
remaining_capacity = total_capacity - current_users
utilization_percentage = (current_users / total_capacity) * 100
available_capacity_percentage = 100 - utilization_percentage
print("---------- CAPACITY ANALYSIS -----------")
print("Total capacity: ", total_capacity, "users")
print("Current users: ", current_users)
print("Remaining capacity: ", remaining_capacity, "users")
print(f"Utilization: {utilization_percentage:.2f}%")
print(f"Available capacity: {available_capacity_percentage:.2f}%")
print()
print()
#Part D: Generate Boolean alerts
budget_exceeded = monthly_cost > monthly_budget
high_utilization = utilization_percentage >= 80
server_overloaded = remaining_capacity < 0
attention_required = high_utilization or budget_exceeded
print("---------- MONITORING ALERTS -----------")
print("Monthly budget exceeded:", budget_exceeded)
print("High utilization alert:", high_utilization)
print("Server overloaded:", server_overloaded)
print("Attention required:", attention_required)
print("=" * 62)