"""
Day 2: Lists, Dictionaries, and Loops
Skill Area: Python Fundamentals for Sports Data Analytics

This lesson covers:
- Lists: storing collections of data
- Dictionaries: organizing data with key-value pairs
- Loops: automating repetitive tasks

Assignments and review tasks included.
"""

#%% 
# --- Lists ---
# Store player names in a list
player_names = ["Neymar", "Messi", "Ronaldo", "Mbappe", "Salah"]
print("Player Names:", player_names)

#%% 
# Assignment 1: Add "Haaland" to the list and print the updated list
# TODO: Add "Haaland" to player_names and print the updated list.

# --- Your answer for Assignment 1 below ---
# (Write your code here)
player_names.append("Haaland")
print("Updated Player Names:", player_names)

#%% 
# --- Dictionaries ---
# Store player stats in a dictionary
player_stats = {
    "Neymar": {"goals": 231, "age": 31, "position": "Forward"},
    "Messi": {"goals": 700, "age": 36, "position": "Forward"},
    "Ronaldo": {"goals": 750, "age": 38, "position": "Forward"},
    "Mbappe": {"goals": 200, "age": 24, "position": "Forward"},
    "Salah": {"goals": 180, "age": 31, "position": "Forward"}
}
print("Player Stats:", player_stats)

#%% 
# Assignment 2: Add stats for "Haaland"
# TODO: Add Haaland's stats to player_stats and print the updated dictionary.

# --- Your answer for Assignment 2 below ---
# (Write your code here)
player_stats["Haaland"] = {"goals": 150, "age": 23, "position": "Forward"}
print("Updated Player Stats:", player_stats)

#%% 
# --- Loops ---
# Print all player names using a for loop
print("All Player Names:")
for name in player_names:
    print(name)

#%% 
# Print all player stats using a for loop
print("All Players Stats:")
for player in player_stats:
    print((f"{player}: Goals={player_stats[player]['goals']}, Age={player_stats[player]['age']}, Position={player_stats[player]['position']}"))

#%% 
# Assignment 3: Print only players with more than 300 goals
# TODO: Use a for loop to print names and goals for players with >300 goals.

# --- Your answer for Assignment 3 below ---
# (Write your code here)
for player in player_stats: 
    if player_stats[player]['goals'] > 300:
        print (f"{player}: Goals={player_stats[player]['goals']}")

#%% 
# --- Review Task ---
print("Review Task:")
print("What is the difference between a list and a dictionary in Python?")
#- List: Ordered collection, accessed by index.
#- Dictionary: Unordered collection, accessed by key.


#%% 
# --- Project Task ---
print("Project Task:")
print("1. Create a list of 5 players (already done above).")
print("2. Build a dictionary with their stats (goals, age, position) (already done above).")
print("3. Write a loop to print each player’s name and stats (already done above).")
print("4. Write a for loop to print only players with more than 300 goals (see Assignment 3).")
print("Try modifying the data or adding new players to practice!")
#1
player_names = ["Zach, Edson, Ritchie, Noah, Spencer"]
print(player_names)
#2
player_stats = {
    "Zach": {"goals": 120, "age": 28, "position": "Midfielder"},
    "Edson": {"goals": 95, "age": 30, "position": "Defender"},
    "Ritchie": {"goals": 150, "age": 27, "position": "Forward"},
    "Noah": {"goals": 80, "age": 25, "position": "Goalkeeper"},
    "Spencer": {"goals": 110, "age": 29, "position": "Midfielder"}
}
#3
for player in player_stats:
    print(f"{player}: Goals={player_stats[player]['goals']}, Age=({player_stats[player]['age']}), Position={player_stats[player]['position']}")
#4
for player in player_stats:
    if player_stats[player]['goals'] > 300:
        print (f"{player}: Goals={player_stats[player]['goals']}")



"""
End of Day 2 Lesson.
"""
# %% Extra Practice (Optional)
# Create a list of team names
team_names = ["FC Barcelona", "Real Madrid", "Manchester United", "Bayern Munich", "Juventus"]
print(team_names)

# %%
# Create a dictionary of team stats
team_stats = {
    "FC Barcelona": {"titles": 26, "founded": 1899},
    "Real Madrid": {"titles": 34, "founded": 1902},
    "Manchester United": {"titles": 20, "founded": 1878},
    "Bayern Munich": {"titles": 31, "founded": 1900},
    "Juventus": {"titles": 36, "founded": 1897}}

# %%
# Print team names and stats using loops
for team in team_stats:
    print(f"{team}: Titlees ={team_stats[team]['titles']}, Founded={team_stats[team]['founded']}]")
# %%
# Print teams with more than 25 titles
for team in team_stats:
    if team_stats[team]['titles'] > 25:
        print(f"{team}: Titles={team_stats[team]['titles']}")
# %%
