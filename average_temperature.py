# Name: Neha Beldar
# Week 1 Internship Task

print("---- Average Temperature Calculator ----")

days = int(input("Enter number of days: "))
total = 0

for i in range(days):
    temp = float(input(f"Enter temperature for day {i+1}: "))
    total += temp

average = total / days
print("Average Temperature:", average)

print("\nTask Completed Successfully!")