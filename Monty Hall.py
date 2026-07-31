import numpy as np

def monty_hall_play_simulation(switch):
    doors = [0, 1, 2]  # Representing the three doors
    car = np.random.choice(doors) # Randomly place the car behind one of the doors
    choice = np.random.choice(doors) # Randomly select a door as the contestant's initial choice

    #Monty opens a door that is not the contestant's choice and has a goat
    remaining_doors = [door for door in doors if door != choice and door != car]
    monty_opens = np.random.choice(remaining_doors)

    if switch:
        # If the player switches, they choose the remaining door
        choice = [door for door in doors if door != choice and door != monty_opens][0]

    return choice == car

n = 1_000_000
victories_switch = sum(monty_hall_play_simulation(switch=True) for _ in range(n))
victories_stay = sum(monty_hall_play_simulation(switch=False) for _ in range(n))

print(f"Probability of winning by switching: {victories_switch / n:.4f}")
print(f"Probability of winning by staying: {victories_stay / n:.4f}")