import numpy as np

def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:

    # print(a)
    # print(b)
    a_rows = len(a)
    a_cols = len(a[0])
    # print("A rows: ", a_rows)
    # print("A cols: ", a_cols)

    b_rows = len(b)
    b_cols = len(b[0])
    # print("B rows: ", b_rows)
    # print("B cols: ", b_cols)

    if a_cols != b_rows: 
        return -1

    return np.matmul(a, b)




    