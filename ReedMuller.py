import random
from PIL import Image
import matplotlib.pyplot as plt

# Ka atlieka: sukuria dvimati n x m masyva sudaryta is vienetu
# Parametrai: n - eiluciu skaicius, m - stulpeliu skaicius
# Grazinamas rezultatas: dvimatis n x m masyvas sudarytas is vienetu
def onesMatrix(n, m):
    res = []
    for _ in range(n):
        res.append([1 for _ in range(m)])
    return res

# Ka atlieka: sukuria dvimati n x m masyva sudaryta is nuliu
# Parametrai: n - eiluciu skaicius, m - stulpeliu skaicius
# Grazinamas rezultatas: dvimatis n x m masyvas sudarytas is nuliu
def zerosMatrix(n, m):
    res = []
    for _ in range(n):
        res.append([0 for _ in range(m)])
    return res

# Ka atlieka: uzpildo matricos m, i-taja eilute su masyvo data duomenimis pradedant nuo start eilutes
# Parametrai: m - matrica, i - eilutes nr.,
# data - masyvas, kurio duomenis pildysime i m matrica, start - pradines eilutes indeksas
# Grazinamas rezultatas: void
def fillRow(m, i, data, start = 0):
    if(i >= len(m) or i < 0):
        raise Exception("Such row doesn't exist.")

    n = len(m[i]) - start
    if(len(data) != n):
        raise Exception("Given data array doesn't match the size of the row.")

    for x in range(n):
        m[i][x + start] = data[x]


# Ka atlieka: uzpildo matricos m, i-taji stulpeli su masyvo data duomenimis pradedant nuo start stulpelio
# Parametrai: m - matrica, i - stulpelio nr.,
# data - masyvas, kurio duomenis pildysime i m matrica, start - pradinio stulpelio indeksas
# Grazinamas rezultatas: void
def fillCol(m, i, data, start = 0):
    if(i >= len(m[0]) or i < 0):
        raise Exception("Such row doesn't exist.")

    n = len(m) - start
    if(len(data) != n):
        raise Exception("Given data array doesn't match the size of the row.")

    for x in range(n):
        m[x + start][i] = data[x]

# Ka atlieka: sudaro generuojancia matrica G
# Parametrai: m - naturalus skaicius (> 0), antras generuojancios matricos G(1, m) argumentas
# Grazinamas rezultatas: dvimatis matrica G atvaizduojantis masyvas
def generateMatrix(m):
    n = pow(2, m)
    G = zerosMatrix(m + 1, n)
    ones = onesMatrix(1, n)[0]
    fillRow(G, 0, ones)

    for i in range(n):
        col = list(f'{i:0{m}b}')[::-1]
        bits = [int(x) for x in col]
        fillCol(G, i, bits, 1)

    return G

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

# Ka atlieka: duota bitu seka sugadina naudojant tikimybiu masyva ir python random funkcija
# Parametrai: c - bitu masyvas, p - tikimybiu masyvas
# Grazinamas rezultatas: sugadintos bitu sekos masyvas
def corruptStream(c, p):
    for i in range(len(c)):
        x = round(random.random(), 4)
        if(x <= p[i]):
            c[i] = 0 if c[i] == 1 else 1
    return c

# Ka atlieka: gauna dvieju matricu Kronekerio sandauga
# Parametrai: m1 - dvimatis skaiciu masyvas, m2 - dvimatis skaiciu masyvas
# Grazinamas rezultatas: dvimatis n x m masyvas, kur n - matricu eiluciu skaiciaus sandauga,
# o m - matricu stulpeliu skaiciu sandauga
def kronecherProduct(m1, m2):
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

# Ka atlieka: sukuria vienetine matrica dydzio n
# Parametrai: n - naturalus skaicius, kuris nurodo kvadratines matricos dydi
# Grazinamas rezultatas: n x n vienetine matrica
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

# Ka atlieka: saudaugina dvi matricas
# Parametrai: m1 - dvimatis masyvas, m2 - dvimatis masyvas
# Grazinamas rezultatas: dvimatis masyvas, kurio reiksme yra m1 ir m2 matricu sandauga
def matrixMultiplication(m1, m2):
    m = []
    for i in range(len(m1)):
        temp = []
        for x in range(len(m2[i])):
            sum = 0
            for j in range(len(m2)):
                sum += m1[i][j] * m2[j][x]
            temp.append(sum)
        m.append(temp)
    return m

# Ka atlieka: dekoduoja bitu srauta
# Parametrai: c - bitu srauto masyvas, o m - originalaus bitu srauto ilgis
# Grazinamas rezultatas: dekoduotas bitu srautas string formatu
def fastHadamardDecode(c, m):
    w = [[-1 if x == 0 else x for x in c]]
    for i in range(m - 1):
        H = getH(i + 1, m - 1)
        w = matrixMultiplication(w, H)

    maxIndex = 0
    maxValue = abs(w[0][maxIndex])

    for i in range(1, len(w[0])):
        if(abs(w[0][i]) > maxValue):
            maxValue = abs(w[0][i])
            maxIndex = i

    res = list(f'{maxIndex:0{m - 1}b}')[::-1]
    return ('1' if w[0][maxIndex] > 0 else '0') + ''.join(res)

# Ka atlieka: suskaido teksto bitu srauta po 2^7 bitus ir dekoduoja su fastHadamardDecode funkcija
# Parametrai: corruptedTextBitStream - sugadintas teksto bitu srauto masyvas
# Grazinamas rezultatas: dekoduotas bitu srautas string formatu
def fastHadamardDecodeText(corruptedTextBitStream):
    m = 8
    blockSize = pow(2, m - 1)
    decodedBitStream = []
    for i in range(int(len(corruptedTextBitStream) / blockSize)):
        block = corruptedTextBitStream[blockSize * i: blockSize * (i + 1)]
        [decodedBitStream.append(x) for x in fastHadamardDecode(block, m)]
    return decodedBitStream

def bitStreamToText(bitStream):
    blockSize = 8
    decodedText = ""
    for i in range(int(len(bitStream) / blockSize)):
        block = ''.join(bitStream[blockSize * i: blockSize * (i + 1)])
        decodedText += chr(int(block, 2))
    return decodedText

# Ka atlieka: palygina originalia sifruota srauta su sugadintu
# Parametrai: c1 - originalus bitu srautas, c2 - sugadintas bitu sratuas
# Grazinamas rezultatas: nesutampamciu bitu skaicius
def getErrors(c1, c2):
    errors = 0
    for i in range(len(c1)):
        if(c1[i] != c2[i]):
            errors += 1
    return errors

# Ka atlieka: patikrina, ar vartotojo ivestis korektiska
# Parametrai: m - vartotojo ivestis
# Grazinamas rezultatas: true arba false reiksme
def isCorrectBitStream(m):
    for i in m:
        if(i != '0' and i != '1'):
            return False
    return True

# Ka atlieka: gauna vartotojo ivesti bitu vektoriumi
# Parametrai: nera
# Grazinamas rezultatas: korektiska vartotojo ivestis
def getUserInput():
    while(True):
        m = input("Enter a bit sequence: ")
        if(isCorrectBitStream(m)):
            break
        else:
            print("Incorrect format, the input should consist of {0, 1} bits!")
    return m

def isCorrectText(text):
    for letter in text:
        if not((letter >= 'A' and letter <= 'Z') or (letter >= 'a' and letter <= 'z') or (letter == ' ')):
            return False
        
    return True            

# Ka atlieka: gauna vartotojo ivesti tekstu, pavercia i bitu seka ir ja suskaido po 8 bitus
# Parametrai: nera
# Grazinamas rezultatas: bitu masyvas
def getUserInputText():
    while(True):
        text = input("Enter text (use letter only from the english alphabet [A-Z a-z]): ")
        if(isCorrectText(text)):
            break
        else:
            print("Invalid format!")
    return text

# Ka atlieka: kiekviena teksto raide pavercia dvejetainiu kodu (po 8 bitus)
# Parametrai: text - originalus tekstas
# Grazinamas rezultatas: bitu masyvas
def textToBitStream(text):
    bitStream = []
    for letter in text:
        [bitStream.append(x) for x in format(ord(letter), '08b')]
    return bitStream

# Ka atlieka: kiekvienam bitui priskiria tikimybe
# Parametrai: bitStream - bitu masyvas
# Grazinamas rezultatas: tikimybiu masyvas
def getPrecentages(bitStream):
    return [0.2] * len(bitStream)

# Ka atlieka: sugeneruoja bitu srauto paveiksliuka
# Parametrai: bits - bitu masyvas, filename - failo pavadinimas i kuri issaugoti paveiksliuka,
# thickness - liniju storis paveiksliukyje (pagal nutylejima lygus 8)
# Grazinamas rezultatas: issaugo paveiksliuka einamojoje direktoryjoje
def bits_to_bmp(bits, filename, thickness = 8):
    width = len(bits) * thickness
    height = 240
    img = Image.new("RGB", (width, height))

    white = (255, 255, 255)
    black = (0, 0 , 0)

    for i, bit in enumerate(bits):
        color = white if bit == '0' else black
        for s in range(thickness):
            for y in range(height):
                img.putpixel((i * thickness + s, y), color)

    img.save(f'{filename}.bmp', format="BMP")

# print("Select a mode: ")
# print("1. Bit stream mode ")
# print("2. Text mode ")
# userChoice = int(input("Select your choice: "))

# if(userChoice == 1):
#     m = getUserInput()
#     c = encodeBitStream(m)
#     p = getPrecentages(c)

# else:
#     m = textToBitStream(getUserInputText())
#     c = encodeText(m)
#     p = getPrecentages(c)

# c_corrupted = corruptStream(c.copy(), p)
# m1 = fastHadamardDecodeText(c_corrupted)
# print(bitStreamToText(m1))
# print("Total errors: ", getErrors(c, c_corrupted))

# print("Given bit stream: ", m)
# print("Encoded bit stream: " + ''.join([str(x) for x in c]))
# print("Percentages: ", p)
# print("Corrupted encoded bit stream: " + ''.join([str(x) for x in c_corrupted]))
# print("Total errors: ", getErrors(c, c_corrupted))
# print(f'The decoding can fix up to {pow(2, (len(m) - 3)) - 1} errors')
# print("Decoded corrupted bit stream: ", fastHadamardDecode(c_corrupted, len(m)))

m = textToBitStream(getUserInputText())
bits_to_bmp(''.join(m), "Originalus")
p1 = getPrecentages(m)
c = encodeText(m)
p2 = getPrecentages(c)
c_corrupted1 = corruptStream(m, p1)
c_corrupted2 = corruptStream(c, p2)
m1 = fastHadamardDecodeText(c_corrupted2)
bits_to_bmp(''.join([str(x) for x in c_corrupted1]), filename="BeKodavimoDekodavimo")
bits_to_bmp(''.join(m1), "KoduotasDekoduotas")

images = [
    ("Originalus", "Originalus.bmp"),
    ("Be kodavimo ir dekodavimo", "BeKodavimoDekodavimo.bmp"),
    ("Koduotas ir dekoduotas", "KoduotasDekoduotas.bmp")
]

for title, filename in images:
    img = Image.open(filename)

    fig = plt.figure(num=title)
    fig.set_figheight(3)
    plt.imshow(img)
    plt.title(title)
    plt.axis("off")

plt.show()