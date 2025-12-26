import random

def direct_pi(n_pebbles):
    n_hits = 0
    for i in range(n_pebbles):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)
        if (x**2 + y**2) < 1:
            n_hits += 1
    
    return n_hits

# n_pebbles as used in the book is 4000
print(direct_pi(4000))