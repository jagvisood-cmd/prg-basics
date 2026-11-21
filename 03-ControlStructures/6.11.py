current_price = float(input("Current Product Price: "))
previous_price = float(input("Previous product price: "))

discount = int(((previous_price - current_price)*100)/previous_price)

if discount >= 10:
    print("Buy the product!!")
    print(f"Product price reduced by {discount}%")
