# n =4
# i =1
# fact =1
# while(i<=n):
    
#     fact *=i
#     i+=1
#     if (i==n+1):
#         break
# print (fact)
# Input from user
num = int(input("Enter the number of Fibonacci terms: "))

# First two terms
a, b = 0, 1

# Print Fibonacci sequence
print("Fibonacci sequence:", end=" ")

if num >= 1:
    print(a, end=" ")
if num >= 2:
    print(b, end=" ")

# Generate remaining terms
for _ in range(2, num):
    c = a + b
    print(c, end=" ")
    a, b = b, c  # Update values for next iteration







