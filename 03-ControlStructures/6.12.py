number_products = int(input("Number of products purchased: "))
price = int(input("Product price: "))

discount = price * (1 - 0.25)

if number_products <= 2:
    print(f"Amount to pay: {number_products*price}")
else:
    print(f"Amount to pay: {discount*(number_products-2)+2*price}")