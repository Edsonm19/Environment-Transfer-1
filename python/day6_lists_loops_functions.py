# %% -------------------- DAY 6: WARM-UP --------------------
# Practice with a simple weekly workload list

workloads = [850, 1200, 1900, 2600, 2100]

# Hint: try len(), max(), min(), sum()/len() on this list
# Your lines here: 
len_workloads = len(workloads)
max_workload = max(workloads)
min_workload = min(workloads)
avg_workload = sum(workloads) / len(workloads)
print("Number of workloads:", len_workloads)
print("Maximum workload:", max_workload)
print("Minimum workload:", min_workload)
print("Average workload:", avg_workload)

# e.g., len(workloads)



# %% -------------------- LIST PRACTICE --------------------
# Create lists for velocity exposures (made-up values)

andy_velos = [18.7, 19.2, 18.9, 19.8]
noah_velos = [17.5, 18.0, 17.9, 18.3]
zach_velos = [20.1, 20.4, 20.0, 20.7]

# Hint: calculate average velocity using sum(...) / len(...)
# Your line here:
sum_velocities = sum(zach_velos + andy_velos + noah_velos)
print ("Total sum of velocities:", sum_velocities)
len_velocities = len(zach_velos + andy_velos + noah_velos)
print ("Total number of velocity enteries:", len_velocities)
avg_velocity = sum_velocities / len_velocities
print ("Total average volcity:", avg_velocity)



# %% -------------------- LOOP PRACTICE --------------------
# Loop through velocities to detect PR or high-speed exposures

for v in zach_velos:
    # Hint: choose your own PR threshold (ex: >20)
    if ________:
        print(v, "🔥 PR zone")
    else:
        print(v, "Normal high-speed")



# %% -------------------- FUNCTION PRACTICE --------------------
# Build a function to classify speed.
# Hint: Pick your own cut points (ex: >20, >18).

def classify_speed(velo):
    if velo > 20:
        return "Elite"
    elif velo > 18:
        return "High"
    else:
        return "Moderate"

# Hint: print(classify_speed(_____)) to test

print(21,classify_speed(21))
print(19, classify_speed(19))
print(17, classify_speed(17))





# %% -------------------- MINI PROJECT --------------------
# Step 1: Create weekly load list

weekly_loads = [1200, 2300, 900, 2750]

# Step 2: Function to classify weekly load
# Hint: Think in tiers: Light, Moderate, High, Overload

def classify_load(load):
    if load >= 2500:
        return "Overload"
    elif load >= 2000:
        return "High"
    elif load >= 1500:
        return "Moderate"
    else:
        return "Light"

# Step 3: Loop and classify

for l in weekly_loads:
    label = classify_load(l)
    print(l, "->", label)

    # Step 4: Add a message under each result
    # Hint: Choose any conditional message based on label
    # if label == ________:
    #     print("Your message here")

    if label == "Overload": 
        print ("Watch closely and monitor other metrics")
    elif label == "High":
        print ("Note any signs of fatigue")
    elif label == "Moderate":
        print ("Matintain current training")
    else:
        print ("Considering and increase in load")



# %% -------------------- OPTIONAL CHALLENGE --------------------
# Hint: Add RPE list, multiply load × RPE inside a new function,
# then classify using the combined values.
#changed and decided to use time and rpe to calculate load instead
# Your optional work here:\

def classify_load(load):
    if load >= 2500:
        return "Overload"
    elif load >= 2000:
        return "High"
    elif load >= 1500:
        return "Moderate"
    else:
        return "Light"

rpe = [7 , 8, 5, 9]
time = [60, 85, 45, 65] # in minutes
def sub_load(rpe, time):
    return rpe * time

combined_loads = []
for i in range(len(rpe)):
    combined_loads.append(sub_load(rpe[i], time[i]))

for l in combined_loads:
    label = classify_load(l)
    print(l, "->", label)


    if label == "Overload": 
        print ("Watch closely and monitor other metrics")
    elif label == "High":
        print ("Note any signs of fatigue")
    elif label == "Moderate":
        print ("Matintain current training")
    else:
        print ("Considering and increase in load")  
        


# %%
