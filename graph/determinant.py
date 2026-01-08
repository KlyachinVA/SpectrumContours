import numpy as np

def extract(A,binds):
    n = A.shape[0]
    inds = []
    for i in range(n):
        if i not in binds:
            inds.append(i)
    return A[inds].T[inds].T

def det(A):
    n,m = A.shape
    d = 0
    if n != m :
        print(n,m)
        return None

    cur_i = 0
    delta = np.int64(1)
    # print(type(delta))
    cur_j = 0
    col_per = 0

    for cur_j in range(n):
        all_null = True
        for l in range(cur_j,n):
            if A[l,cur_j] != 0:
                # print(A[l,cur_j])
                cur_i = l
                all_null = False
                break
        if all_null:
            d = 0
            return d

        if cur_i != cur_j:
            row = A[cur_i].copy()
            A[cur_i] = A[cur_j]
            A[cur_j] = row
            col_per += 1

        for i in range(cur_j+1,n):
            if A[i][cur_j] != 0:
                A[i] = A[i]*A[cur_j,cur_j] - A[cur_j]*A[i,cur_j]

                delta *= A[cur_j,cur_j]
        # print(A,delta)

    res = 1
    # print(A)
    for i in range(n):
        res *= A[i,i]
    col_per = col_per%2
    sign = -1
    if col_per == 0:
        sign = 1
    return (sign * res)//delta

