# %%

readiness_data = [
    {
        "name": "Adrian",
        "position": "Forward",
        "sleep_hours": 7.5,
        "soreness": 3,
        "fatigue": 2,
        "stress": 2,
        "mood": 4
    },
    {
        "name": "Marcus",
        "position": "Midfielder",
        "sleep_hours": 6.2,
        "soreness": 4,
        "fatigue": 4,
        "stress": 3,
        "mood": 3
    },
    {
        "name": "Chris",
        "position": "Defender",
        "sleep_hours": 8.1,
        "soreness": 1,
        "fatigue": 2,
        "stress": 1,
        "mood": 5
    }
]

# %%

# STEP 1
# Goal: access one player's dictionary.

player = readiness_data[0]

print(player["name"])
print(player["sleep_hours"])
print(player["fatigue"])


# %%

# STEP 2
# Goal: create a function that turns sleep hours into a sleep score.
#
# Sleep scoring rules:
# 8 or more hours = 5
# 7 to 7.99 hours = 4
# 6 to 6.99 hours = 3
# 5 to 5.99 hours = 2
# Less than 5 hours = 1
#
# Hint:
# Start with the highest threshold first.

    # Add your elif / else statements below.
    # Remove pass after you write your logic.


def sleep_score(sleep_hours):
    if sleep_hours >= 8:
        return 5
    elif sleep_hours >= 7:
        return 4
    elif sleep_hours >= 6:
        return 3
    elif sleep_hours >= 5:
        return 2
    else:
        return 1
    pass


# Test your function after you finish it.
# Expected output:
# 5
# 4
# 3
# 1

print(sleep_score(8.2))
print(sleep_score(7.5))
print(sleep_score(6.2))
print(sleep_score(4.8))


# %%

# STEP 3
# Goal: manually calculate readiness for Adrian.
#
# Formula:
# readiness_score = sleep + mood - soreness - fatigue - stress
#
# Expected output:
# Adrian 1

player = readiness_data[0]

# Create variables from the player dictionary.
# Example:
# name = player["name"]

name = player["name"]
position = player["position"]
sleep_hours = player["sleep_hours"]
soreness = player["soreness"]
fatigue = player["fatigue"]
stress = player["stress"]
mood = player["mood"]

# Convert sleep hours into a sleep score.
# Hint:
# sleep = sleep_score(sleep_hours)

sleep = sleep_score(sleep_hours)

# Calculate readiness score.

readiness_score = sleep + mood - soreness - fatigue - stress

# Print name and readiness score.

print(name, readiness_score)

sleep = sleep_score(sleep_hours)

# Calculate readiness score.

readiness_score = sleep + mood - soreness - fatigue - stress

# Print name and readiness score.

print(name, readiness_score)


# %%

# STEP 4
# Goal: turn the manual logic into a reusable function.
#
# The function should take in one player dictionary.
# It should return a new dictionary with:
# name
# position
# readiness_score
#
def readiness_summary(player):
    name = player["name"]
    position = player["position"]
    sleep_hours = player["sleep_hours"]
    soreness = player["soreness"]
    fatigue = player["fatigue"]
    stress = player["stress"]
    mood = player["mood"]

    sleep = sleep_score(sleep_hours)

    readiness_score = sleep + mood - soreness - fatigue - stress

    return {
        "name": name,
        "position": position,
        "readiness_score": readiness_score
    }


print(readiness_summary(readiness_data[0]))


# %%

# STEP 5
# Goal: loop through every player and print each readiness summary.
#
# Expected output:
# {'name': 'Adrian', 'position': 'Forward', 'readiness_score': 1}
# {'name': 'Marcus', 'position': 'Midfielder', 'readiness_score': -5}
# {'name': 'Chris', 'position': 'Defender', 'readiness_score': 6}

for player in readiness_data:
    summary = readiness_summary(player)
    print(summary)


# %%

# STEP 6
# Goal: add a status label outside the function first.
#
# Status rules:
# readiness_score >= 3 means Ready
# readiness_score >= 0 means Monitor
# readiness_score below 0 means Flag
#
# Expected output:
# Adrian 1 Monitor
# Marcus -5 Flag
# Chris 6 Ready

for player in readiness_data:
    summary = readiness_summary(player)

    name = summary["name"]
    readiness_score = summary["readiness_score"]

    if readiness_score >= 3:
        status = "Ready"

    # Add your elif / else logic below.

    elif readiness_score >= 0:
        status = "Monitor"
    else:
        status = "Flag"

    print(name, readiness_score, status)


# %%

# STEP 7
# Challenge:
# Add status directly inside readiness_summary.
#
# After you update the function above, this loop should print:
# {'name': 'Adrian', 'position': 'Forward', 'readiness_score': 1, 'status': 'Monitor'}
# {'name': 'Marcus', 'position': 'Midfielder', 'readiness_score': -5, 'status': 'Flag'}
# {'name': 'Chris', 'position': 'Defender', 'readiness_score': 6, 'status': 'Ready'}

for player in readiness_data:
    print(readiness_summary(player))
# Expected output for Adrian:
# {'name': 'Adrian', 'position': 'Forward', 'readiness_score': 1}

def readiness_summary(player):
    name = player["name"]
    position = player["position"]
    sleep_hours = player["sleep_hours"]
    soreness = player["soreness"]
    fatigue = player["fatigue"]
    stress = player["stress"]
    mood = player["mood"]

    sleep = sleep_score(sleep_hours)

    readiness_score = sleep + mood - soreness - fatigue - stress

    if readiness_score >= 3:
        status = "Ready"
    elif readiness_score >= 0:
        status = "Monitor"
    else:
        status = "Flag"

    return {
        "name": name,
        "position": position,
        "readiness_score": readiness_score,
        "status": status
    }


print(readiness_summary(readiness_data[0]))


# %%

# STEP 5
# Goal: loop through every player and print each readiness summary.
#
# Expected output:
# {'name': 'Adrian', 'position': 'Forward', 'readiness_score': 1}
# {'name': 'Marcus', 'position': 'Midfielder', 'readiness_score': -5}
# {'name': 'Chris', 'position': 'Defender', 'readiness_score': 6}

for player in readiness_data:
    summary = readiness_summary(player)
    print(summary)


# %%

# STEP 6
# Goal: add a status label outside the function first.
#
# Status rules:
# readiness_score >= 3 means Ready
# readiness_score >= 0 means Monitor
# readiness_score below 0 means Flag
#
# Expected output:
# Adrian 1 Monitor
# Marcus -5 Flag
# Chris 6 Ready

for player in readiness_data:
    summary = readiness_summary(player)

    name = summary["name"]
    readiness_score = summary["readiness_score"]

    if readiness_score >= 3:
        status = "Ready"
    elif readiness_score >= 0:
        status = "Monitor"
    else:
        status = "Flag"

    print(name, readiness_score, status)


# %%

# STEP 7
# Challenge:
# Add status directly inside readiness_summary.
#
# After you update the function above, this loop should print:
# {'name': 'Adrian', 'position': 'Forward', 'readiness_score': 1, 'status': 'Monitor'}
# {'name': 'Marcus', 'position': 'Midfielder', 'readiness_score': -5, 'status': 'Flag'}
# {'name': 'Chris', 'position': 'Defender', 'readiness_score': 6, 'status': 'Ready'}

for player in readiness_data:
    print(readiness_summary(player))
    
# %%
# all the code together
readiness_data = [
    {
        "name": "Adrian",
        "position": "Forward",
        "sleep_hours": 7.5,
        "soreness": 3,
        "fatigue": 2,
        "stress": 2,
        "mood": 4
    },
    {
        "name": "Marcus",
        "position": "Midfielder",
        "sleep_hours": 6.2,
        "soreness": 4,
        "fatigue": 4,
        "stress": 3,
        "mood": 3
    },
    {
        "name": "Chris",
        "position": "Defender",
        "sleep_hours": 8.1,
        "soreness": 1,
        "fatigue": 2,
        "stress": 1,
        "mood": 5
    }
]
# %%
player = readiness_data[0]

print(player["name"])
print(player["sleep_hours"])
print(player["fatigue"])
# %%

def sleep_score(sleep_hours):
    if sleep_hours >= 8:
        return 5
    elif sleep_hours >= 7:
        return 4
    elif sleep_hours >= 6:
        return 3
    elif sleep_hours >= 5:
        return 2
    else:
        return 1
print(sleep_score(8.2))
print(sleep_score(7.5))
print(sleep_score(6.2))
print(sleep_score(4.8))
# %%
player = readiness_data[0]

name = player["name"]
position = player["position"]
sleep_hours = player["sleep_hours"]
soreness = player["soreness"]
fatigue = player["fatigue"]
stress = player["stress"]
mood = player["mood"]

sleep = sleep_score(sleep_hours)

readiness_score = sleep + mood - soreness - fatigue - stress

print(name, readiness_score)
# %%
def readiness_summary(player):
    name = player["name"]
    position = player["position"]
    sleep_hours = player["sleep_hours"]
    soreness = player["soreness"]
    fatigue = player["fatigue"]
    stress = player["stress"]
    mood = player["mood"]

    sleep = sleep_score(sleep_hours)

    readiness_score = sleep + mood - soreness - fatigue - stress

    if readiness_score >= 3:
        status = "Ready"
    elif readiness_score >= 0:
        status = "Monitor"
    else:
        status = "Flag"

    return {
        "name": name,
        "position": position,
        "readiness_score": readiness_score,
        "status": status
    }
print(readiness_summary(readiness_data[0]))
# %%
for player in readiness_data:
    summary = readiness_summary(player)
    print(summary)
# %%
for player in readiness_data:
    summary = readiness_summary(player)

    name = summary["name"]
    readiness_score = summary["readiness_score"]
    status = summary["status"]

    print(name, readiness_score, status)