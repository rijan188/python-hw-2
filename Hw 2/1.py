amount = 600   #  of input

if amount < 500:
    discount = 0
elif amount <= 1000:
    discount = amount * 0.05
else:
    discount = amount * 0.10

print("Final amount:", amount - discount)