from Matrix import generateMatrix

# Ką atlieka: užkoduoja duotą bitų seką, naudojant generuojančią matricą G
# Parametrai: msg - bitų seka string pavidalu, m - parametras m RM(1, m)
# Grąžinamas rezultatas: užkoduotos bitų sekos masyvas 
def encodeBitStream(msg, m):
    cols = pow(2, m)
    rows = m + 1

    G = generateMatrix(m)
    c = [0] * cols

    for i in range(cols):
        temp = 0
        for x in range(rows):
            if(msg[x] == '0'):
                continue
            temp ^= G[x][i]

        c[i] = temp

    return c

# Ką atlieka: kiekvieną raidę paverčia dvejetainiu kodu ir užkoduoja, naudojant encodeBitStream funkciją
# Parametrai: text - vartotojo įvestas tekstas, m - parametras m RM(1, m)
# Grąžinamas rezultatas: užkoduotos bitų sekos masyvas 
def encode(text, m):
    c = []
    blockSize = m + 1
    for i in range(len(text) // blockSize):
        block = ''.join(text[blockSize * i: blockSize * (i + 1)])
        [c.append(x) for x in encodeBitStream(block, m)]
    return c