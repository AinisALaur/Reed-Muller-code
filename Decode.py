from Matrix import matrixMultiplication, kronecherProduct, getIdentity

# Globalus kintamasis, kuris pernaudoja jau sugeneruotas H(i, m) matricas
HMatrixes = {}

# Ką atlieka: sudaro H(i, m) matricą
# Parametrai: matricos H parametrai i ir m
# Grąžinamas rezultatas: dvimatis masyvas, kuris vaizduoja H(i, m) matricą
def getH(i, m):
    k = pow(2, m - i)
    l = pow(2, i - 1)

    I1 = getIdentity(k)
    I2 = getIdentity(l)

    H = [[1, 1], 
         [1, -1]]

    return kronecherProduct(kronecherProduct(I1, H), I2)

# Ką atlieka: dekoduoja bitų srautą
# Parametrai: c - bitų srauto masyvas, o n - originalaus bitų srauto ilgis
# Grąžinamas rezultatas: dekoduotas bitų srautas string formatu
def decodeBitStream(c, n):
    w = [[-1 if x == 0 else x for x in c]]
    for i in range(n - 1):
        key = (i + 1, n - 1)

        if key not in HMatrixes:
            HMatrixes[key] = getH(i + 1, n - 1)

        w = matrixMultiplication(w, HMatrixes[key])

    maxIndex = 0
    maxValue = abs(w[0][maxIndex])

    for i in range(1, len(w[0])):
        if(abs(w[0][i]) > maxValue):
            maxValue = abs(w[0][i])
            maxIndex = i

    res = list(f'{maxIndex:0{n - 1}b}')[::-1]
    return ('1' if w[0][maxIndex] > 0 else '0') + ''.join(res)

# Ką atlieka: suskaido teksto bitų srautą po 2^(m) bitus ir dekoduoja su decodeBitStream funkcija
# Parametrai: corruptedTextBitStream - sugadintas teksto bitų srauto masyvas, m - parametras, 
# padding - kiek buvo pridėtų papildomų 0
# Grąžinamas rezultatas: dekoduotas bitų srautas string formatu
def decode(corruptedTextBitStream, m, padding):
    blockSize = pow(2, m)
    decodedBitStream = []
    for i in range(len(corruptedTextBitStream) // blockSize):
        block = corruptedTextBitStream[blockSize * i: blockSize * (i + 1)]
        [decodedBitStream.append(x) for x in decodeBitStream(block, m + 1)]
    return (''.join(decodedBitStream))[padding:]