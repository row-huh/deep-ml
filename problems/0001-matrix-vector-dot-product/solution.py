import numpy as np

def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.

    a1 = len(a)
    a2 = len(a[0])
    b1 = len(b)

    if a2 != b1:
        return -1

    return list(np.dot(a, b))
