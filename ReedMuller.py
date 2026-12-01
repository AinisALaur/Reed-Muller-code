import numpy as np
import random

def generateMatrix(m):
    n = pow(2, m)
    G = np.zeros((m + 1, n), dtype = int)
    G[0] = np.ones(n)

    for i in range(n):
        col = np.array(list(f'{i:0{m}b}')[::-1])
        bits = col.astype(int) 
        G[1:, i] = bits

    return G

def encodeBitStream(m):
    m = str(m)
    n = len(m) - 1

    cols = pow(2, n)
    rows = n + 1

    G = generateMatrix(n)
    c = np.zeros(cols, dtype = int)

    for i in range(cols):
        temp = 0
        for x in range(rows):
            if(m[x] == '0'):
                continue
            temp ^= G[x, i]

        c[i] = temp

    return c

def corruptStream(c, p):
    for i in range(len(c)):
        x = round(random.random(), 4)
        if(x <= p[i]):
            c[i] = 0 if c[i] == 1 else 1
    return c

def fillWithZeros(n, m):
    return [[[0] * m for _ in range(n)]]

def hadamarMultiplication(m1, m2):
    n1 = len(m1)
    n2 = len(m2)
    m = []

    for i in range(n1):             
        for k in range(n2):
            row = []
            for j in range(len(m1[0])):
                row += [m1[i][j] * x for x in m2[k]]
            m.append(row)

    return m

def getIdentity(n):
    if(n == 0):
        return [[1]]

    m = []
    for i in range(n):
        temp = []
        for x in range(n):
            if(i == x):
                temp.append(1)
            else:
                temp.append(0)
        m.append(temp)
    return m
    
def getH(i, m):
    k = pow(2, m - i)
    l = pow(2, i - 1)

    I1 = getIdentity(k)
    I2 = getIdentity(l)

    H = [[1, 1], 
         [1, -1]]

    return hadamarMultiplication(hadamarMultiplication(I1, H), I2)

# def fastHadamardDecode(c):
#     n = len(c)
#     H = getHMatrix(n)
#     w = [int(x) if x == 1 else -1 for x in c]
#     print(w)
    

#     return H

# m = input("Enter a bit sequence: ")
# p = [0.5] * pow(2, len(m) - 1)

# c = encodeBitStream(m)
# c_corrupted = corruptStream(c.copy(), p)

# print("Given bit stream: ", m)
# print("Encoded bit stream: ", c)
# print("Percentages: ", p)
# print("Corrupted encoded bit stream: ", c_corrupted)
# print(fastHadamardDecode(c_corrupted))


for row in getH(1, 3):
    print(row)