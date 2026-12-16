def find_smallest_three(x, y, z):
    """Return the smallest of three numbers."""
    smallest = x
    if y < smallest:
        smallest = y
    if z < smallest:
        smallest = z
    return smallest

print(find_smallest_three(5, 4, 3))