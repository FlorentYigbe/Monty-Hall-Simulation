# Monte Carlo Simulation - Monty Hall Problem

## Overview

This exercise solves the famous Monty Hall problem using the Monte Carlo method: a technique that uses repeated random sampling to approximate a numerical result.

## Concept

There are 3 doors. Behind one is a car, behind the other two are goats. The contestant picks a door, then the host — who knows where the car is — opens one of the remaining doors, always revealing a goat. The contestant can then stay with their original door, or switch to the other unopened one.

Intuition suggests the odds are 50/50, but that's wrong.

**If you stay:** you only win if your first guess was the car.
**P(win | stay) = 1/3**

**If you switch:** you win whenever your first guess was a goat, since the host is forced to reveal the other goat, leaving the car behind the remaining door.
**P(win | switch) = 2/3**

The more games we simulate, the closer the observed win rates converge to these true probabilities (**Law of Large Numbers**).

## Results

```
Win rate when staying:    33.32%
Win rate when switching:  66.71%
```

Switching wins about **twice as often** as staying.
