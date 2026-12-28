from Matrix import matrixMultiplication, kronecherProduct, getIdentity

from Helpers import toStrArray

# Ka atlieka: sudaro H(i, m) matrica
# Parametrai: matricos H parametrai i ir m
# Grazinamas rezultatas: dvimatis masyvas, kuris vaizduoja H(i, m) matrica
def getH(i, m):
    k = pow(2, m - i)
    l = pow(2, i - 1)

    I1 = getIdentity(k)
    I2 = getIdentity(l)

    H = [[1, 1], 
         [1, -1]]

    return kronecherProduct(kronecherProduct(I1, H), I2)

# Ka atlieka: dekoduoja bitu srauta
# Parametrai: c - bitu srauto masyvas, o n - originalaus bitu srauto ilgis
# Grazinamas rezultatas: dekoduotas bitu srautas string formatu
def decodeBitStream(c, n):
    w = [[-1 if x == 0 else x for x in c]]
    for i in range(n - 1):
        H = getH(i + 1, n - 1)
        w = matrixMultiplication(w, H)

    maxIndex = 0
    maxValue = abs(w[0][maxIndex])

    for i in range(1, len(w[0])):
        if(abs(w[0][i]) > maxValue):
            maxValue = abs(w[0][i])
            maxIndex = i

    res = list(f'{maxIndex:0{n - 1}b}')[::-1]
    return ('1' if w[0][maxIndex] > 0 else '0') + ''.join(res)

# Ka atlieka: suskaido teksto bitu srauta po 2^7 bitus ir dekoduoja su decodeBitStream funkcija
# Parametrai: corruptedTextBitStream - sugadintas teksto bitu srauto masyvas, m - parametras 
# Grazinamas rezultatas: dekoduotas bitu srautas string formatu
def decode(corruptedTextBitStream, m, padding):
    blockSize = pow(2, m)
    decodedBitStream = []
    for i in range(len(corruptedTextBitStream) // blockSize):
        block = corruptedTextBitStream[blockSize * i: blockSize * (i + 1)]
        [decodedBitStream.append(x) for x in decodeBitStream(block, m + 1)]
    return (''.join(decodedBitStream))[padding:]