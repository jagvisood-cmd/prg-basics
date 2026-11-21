facebook = bool(input("Facebook: "))
twitter = bool(input("Twitter: "))
instagram = bool(input("Instagram: "))

if facebook == True and twitter == True:
    print("You are a good influencer!")
elif facebook == True and instagram == True:
    print("You are a good influencer!")
elif instagram == True and  twitter == True:
    print("You are a good influencer!")
    