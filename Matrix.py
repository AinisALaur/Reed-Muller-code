from Helpers import toIntArray

# Ką atlieka: sukuria dvimatį n x m masyvą, sudarytą iš nulių
# Parametrai: n - eilučių skaičius, m - stulpelių skaičius
# Grąžinamas rezultatas: dvimatis n x m masyvas, sudarytas iš nulių
def zerosMatrix(n, m):
    res = []
    for _ in range(n):
        res.append([0 for _ in range(m)])
    return res

# Ką atlieka: sukuria dvimatį n x m masyvą, sudarytą iš vienetų
# Parametrai: n - eilučių skaičius, m - stulpelių skaičius
# Grąžinamas rezultatas: dvimatis n x m masyvas, sudarytas iš vienetų
def onesMatrix(n, m):
    res = []
    for _ in range(n):
        res.append([1 for _ in range(m)])
    return res

# Ką atlieka: užpildo matricos m i-tąją eilutę su masyvo data duomenimis, pradedant nuo start eilutės
# Parametrai: m - matrica, i - eilutės nr.,
# data - masyvas, kurio duomenis pildysime į m matricą, start - pradinės eilutės indeksas
# Grąžinamas rezultatas: void
def fillRow(m, i, data, start = 0):
    if(i >= len(m) or i < 0):
        raise Exception("Such row doesn't exist.")

    n = len(m[i]) - start
    if(len(data) != n):
        raise Exception("Given data array doesn't match the size of the row.")

    for x in range(n):
        m[i][x + start] = data[x]


# Ką atlieka: užpildo matricos m i-tąjį stulpelį su masyvo data duomenimis, pradedant nuo start stulpelio
# Parametrai: m - matrica, i - stulpelio nr.,
# data - masyvas, kurio duomenis pildysime į m matricą, start - pradinio stulpelio indeksas
# Grąžinamas rezultatas: void
def fillCol(m, i, data, start = 0):
    if(i >= len(m[0]) or i < 0):
        raise Exception("Such row doesn't exist.")

    n = len(m) - start
    if(len(data) != n):
        raise Exception("Given data array doesn't match the size of the row.")

    for x in range(n):
        m[x + start][i] = data[x]

# Ką atlieka: sudaro generuojančią matricą G
# Parametrai: m - natūralus skaičius (> 0), antras generuojančios matricos G(1, m) argumentas
# Grąžinamas rezultatas: dvimatis matricą G atvaizduojantis masyvas
def generateMatrix(m):
    n = pow(2, m)
    G = zerosMatrix(m + 1, n)
    ones = onesMatrix(1, n)[0]
    fillRow(G, 0, ones)

    for i in range(n):
        col = list(f'{i:0{m}b}')[::-1]
        bits = toIntArray(col)
        fillCol(G, i, bits, 1)

    return G

# Ką atlieka: sukuria vienetinę matricą dydžio n
# Parametrai: n - natūralus skaičius, kuris nurodo kvadratinės matricos dydį
# Grąžinamas rezultatas: n x n vienetinė matrica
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

# Ką atlieka: sudaugina dvi matricas
# Parametrai: m1 - dvimatis masyvas, m2 - dvimatis masyvas
# Grąžinamas rezultatas: dvimatis masyvas, kurio reikšmė yra m1 ir m2 matricų sandauga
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

# Ką atlieka: gauna dviejų matricų Kronekerio sandaugą
# Parametrai: m1 - dvimatis skaičių masyvas, m2 - dvimatis skaičių masyvas
# Grąžinamas rezultatas: dvimatis n x m masyvas, kur n - matricų eilučių skaičių sandauga,
# o m - matricų stulpelių skaičių sandauga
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