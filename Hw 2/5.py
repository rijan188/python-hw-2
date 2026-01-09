products = ("Rice", "Sugar", "Oil")
stock = [10, 15, 8]

print("Available items:")
for i in range(len(products)):
    print(products[i], ":", stock[i])

item = input("Enter item name: ")
qty = int(input("Enter quantity: "))

if item in products:
    index = products.index(item)
    if stock[index] >= qty:
        stock[index] -= qty
        print("Purchase done")
    else:
        print("Not enough stock")
else:
    print("Item not found")

print("Updated stock:")
for i in range(len(products)):
    print(products[i], ":", stock[i])
