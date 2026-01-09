num = int(input("Enter a number: "))

# Factorial
fact = 1
for i in range(1, num + 1):
    fact = fact * i
print("Factorial:", fact)

# Fibonacci
a, b = 0, 1
print("Fibonacci series:")
while a <= num:
    print(a, end=" ")
    a, b = b, a + b
print()

# Prime check
if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")
else:
    print("Not Prime")
