###
# Calculates and prints the total washing time.
#
# A washing machine allows you to wash a jacket, which takes
# 40 minutes, wash underwear, which takes 70 minutes, and wash shoes,
# which takes 20 minutes. In addition, it is possible to program
# an additional rinse (15 minutes) and an additional spin (9 minutes).
#
total_washing_time = 0
program = input('Select washing program: (j)acket, (u)nderwear, (s)hoes:')
extra_rinse = input('Extra rinse? (y/n)')
extra_spin = input('Extra spin? (y/n)')

j = 40 
u = 70 
s = 20
rinse = 15
spin = 9

if extra_rinse == "y":
    extra_rinse = True
else:
    extra_rinse = False

if extra_spin == "y":
    extra_spin = True
else:
    extra_spin = False

if program == "jacket":
    total_washing_time += j
    if extra_rinse == True:
        total_washing_time += rinse
        if extra_spin == True:
            total_washing_time += spin        
elif program == "underwear":
    total_washing_time += u
    if extra_rinse == True:
        total_washing_time += rinse
        if extra_spin == True:
            total_washing_time += spin
elif program == "shoes":
    total_washing_time += s
    if extra_rinse == True:
        total_washing_time += rinse
        if extra_spin == True:
            total_washing_time += spin

print(f"washing_product = {program}")
print(f"rinse = {extra_rinse}")
print(f"spin = {extra_spin}")
print(f"Total washing time: {total_washing_time} minutes")