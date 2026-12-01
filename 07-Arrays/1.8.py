computer_games = ["Minecraft", "Fortnite", "Cyberpunk 2077", "The Witcher 3",
    "League of Legends", "Valorant", "Grand Theft Auto V", 
    "Elden Ring", "Apex Legends", "Call of Duty: Warzone"
]
count = 0
while count < len(computer_games):
    for i in range(len(computer_games)):
        count += i
        for item in computer_games:
            sort_game = sorted(item)
            print(i, sort_game)