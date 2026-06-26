#%% 
# 🧠 DAY 3: Functions & Basic I/O
# Goal: Learn how to define, call, and return values from functions
# and use input/output to make interactive programs related to sports performance.

print("Welcome to Day 3: Functions & Basic I/O")
print("Today's topics:")
print("1. Defining functions")
print("2. Using return values")
print("3. Getting user input")
print("4. Building a mini project")
print("5. Quick quiz and review")

#%% 
# 🏋️ 1. Warm-Up: What is a function?

def greet_player(name):
    print(f"Welcome to training, {name}!")

# Try calling the function
greet_player("Edson")

# 🧩 YOUR CODE HERE:
# Call the function again with your own name below.
# Example:
# greet_player("Zach")
def greet_player(name):
    print(f"Welcome to trainging, {name}!")

#%% 
# 💡 2. Simple Function with a Return Value

def total_workload(sessions, load_per_session):
    total = sessions * load_per_session
    return total

# Test the function
weekly_load = total_workload(5, 320)
print(f"Weekly load: {weekly_load} units")

# 🧩 YOUR CODE HERE:
# Modify this cell to calculate the average load per day (divide by 7)
# Example:
# average_load = total / 7
# print(f"Average daily load: {average_load}")
def average_daily_load(sessions, load_per_session):
    total = sessions * load_per_session
    average = total/7
    return average

#%% 
# 🧮 3. User Input & Basic I/O

name = input("Enter player name: ")
sessions = int(input("How many training sessions this week? "))
load = int(input("Enter average session load: "))

def total_workload(sessions, load):
    return sessions * load

total = total_workload(sessions, load)
print(f"{name}'s weekly workload = {total} units")

# 🧩 YOUR CODE HERE:
# Modify the print statement to also show
# the average load per session and total sessions.
# Example:
# print(f"{name}'s weekly workload = {total} units across {sessions} sessions "
#       f"(Average: {load} units per session)")
print(f"{name}'s weekly workload = {total} units across {sessions} sessions"
        f"(Average: {load} units per session)")

#%% 
# ⚽ 4. Sport Performance Mini Project

def classify_load(total_load):
    if total_load > 2500:
        return "Overload Week"
    elif total_load > 2000:
        return "High Load Week"
    elif total_load > 1000:
        return "Moderate Load Week"
    else:
        return "Light Load Week"

player_name = input("Player name: ")
total = int(input("Enter total weekly load: "))

print(f"{player_name} had a {classify_load(total)}.")
print("Keep training smart and recovering well!")

# 🧩 YOUR CODE HERE:
# Add one more message based on classification.
# Example:
# if total > 2000:
#     print("Time for recovery!")
# else:
#     print("Good balance — keep it up!")
if total <= 500:
    print ("undertraining week")
elif total >500 and total <=1000:
    print ("light training week")



#%% 
# 📝 5. Review

print("Review Summary:")
print("- Functions help make code reusable and organized.")
print("- You can use them to calculate and classify performance metrics.")
print("- User input allows interaction to personalize results.")
print("Great job finishing Day 3!")

# 🧩 YOUR CODE HERE:
# Add your own short reflection as a comment.
# Example:
# # Functions make it easier to analyze multiple players without rewriting code.


#%% 
# 🧩 6. QUIZ: Functions & Basic I/O

print("QUIZ TIME 🧠")

# Q1
print("\nQ1: What keyword do you use to define a function in Python?")
# 🧩 YOUR CODE HERE: def
# Example:
# # def

# Q2
print("\nQ2: What does the 'return' statement do inside a function?")
# 🧩 YOUR CODE HERE: the return statement sends data back to the caller and ends the function
# Example:
# # It sends data back to the caller and ends the function.

# Q3
print("\nQ3: How do you get user input in Python?")
# 🧩 YOUR CODE HERE: use input()
# Example:
# # Use the input() function.

# Q4
print("\nQ4: Modify and run the code below to find average weekly load.")

def average_weekly_load(sessions, load_per_session):
    total = sessions * load_per_session
    # 🧩 YOUR CODE HERE:total/7 and find the return
    # Divide total by 7 and return the result
    # Example:
    # return total / 7
    return total

print("Example test ->", average_weekly_load(5, 400))


#%% 
# ✅ END OF DAY 3
print("✅ Congratulations! You’ve completed Day 3: Functions & Basic I/O.")
print("Next up: Day 4 — Conditionals and Logic in Sports Data!")
