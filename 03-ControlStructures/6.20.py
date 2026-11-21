decimal = int(input("Enter decimal number: "))
number = decimal
binary = ""

while number > 0:
    remainder = number % 2
    binary = str(remainder) + binary
    number = number // 2

if binary == "":
    decimal = 0

print(f"{decimal}(10) = {binary}(2)")