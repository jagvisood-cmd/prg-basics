print("SURVEY")

q1 = input("Are you interested in computer science? (y/n): ")
q2 = input("Do you like playing computer games? (y/n): ")
q3 = input("Do you have an Instagram account? (y/n): ")

interested_cs = q1 == "y"
plays_games = q2 == "y"
has_instagram = q3 == "y"

print("SURVEY RESULTS")
print(f"Interested in computer science: {'Yes' if interested_cs else 'No'}")
print(f"Playing computer games: {'Yes' if plays_games else 'No'}")
print(f"Has an Instagram account: {'Yes' if has_instagram else 'No'}")