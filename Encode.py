from Matrix import generateMatrix

# Ka atlieka: uzkoduoja duota bitu seka naudodjant generuojancia matrica G
# Parametrai: m - bitu seka string pavidalu
# Grazinamas rezultatas: uzkoduotos bitu sekos masyvas 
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

# Ka atlieka: kiekviena raide pavercia dvejetainiu kodu ir uzkoduoja naudojant encodeBitStream funkcija
# Parametrai: text - vartotojo ivestas tekstas
# Grazinamas rezultatas: uzkoduotos bitu sekos masyvas 
def encodeText(text, m):
    c = []
    blockSize = m + 1
    for i in range(len(text) // blockSize):
        block = ''.join(text[blockSize * i: blockSize * (i + 1)])
        [c.append(x) for x in encodeBitStream(block, m)]
    return c