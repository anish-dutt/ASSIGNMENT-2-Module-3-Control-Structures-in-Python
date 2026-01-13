total_sum = 0
n = int(input("Enter a number: "))
for num in range(1, n+1):
    total_sum += num
print(f"The sum of integers from 1 to {n} is: {total_sum}\n")

#alternative
print("Here is an alternative\n check the code\n")
na = int(input("Enter a number: "))
total_sumalt = sum(range(1,na+1))
print(f"The sum of integers from 1 to {na} is : {total_sumalt}")