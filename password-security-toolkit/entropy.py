import math


def calculate_entropy(password):
    # Assuming full ASCII printable character pool
    pool_size = 94
    entropy = len(password) * math.log2(pool_size)
    return round(entropy, 2)
