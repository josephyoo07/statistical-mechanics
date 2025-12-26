import random

def markov_pi(lower, upper):
    n_hits = 0 
    x = 1
    y = 1
    for i in range (4000):
        dx = random.uniform(lower, upper)
        dy = random.uniform(lower, upper)
        if abs(x + dx) < 1 and abs(y + dy) < 1:
            x += dx
            y += dy
        if (x**2 + y**2) < 1:
            n_hits += 1
    return n_hits
# lower and upper determined experiemntally 

print(markov_pi(-1, 1))