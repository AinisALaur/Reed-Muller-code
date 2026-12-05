from Matrix import onesMatrix, generateMatrix

# Ka atlieka: uzkoduoja duota bitu seka naudodjant generuojancia matrica G
# Parametrai: m - bitu seka string pavidalu
# Grazinamas rezultatas: uzkoduotos bitu sekos masyvas 
def encodeBitStream(m):
    m = str(m)
    n = len(m) - 1

    cols = pow(2, n)
    rows = n + 1

    G = generateMatrix(n)
    c = onesMatrix(1, cols)[0]

    for i in range(cols):
        temp = 0
        for x in range(rows):
            if(m[x] == '0'):
                continue
            temp ^= G[x][i]

        c[i] = temp

    return c

# Ka atlieka: kiekviena raide pavercia dvejetainiu kodu ir uzkoduoja naudojant encodeBitStream funkcija
# Parametrai: text - vartotojo ivestas tekstas
# Grazinamas rezultatas: uzkoduotos bitu sekos masyvas 
def encodeText(text):
    c = []
    blockSize = 8
    for i in range(len(text) // blockSize):
        block = ''.join(text[blockSize * i: blockSize * (i + 1)])
        [c.append(x) for x in encodeBitStream(block)]
    return c