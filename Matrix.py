from Helpers import toIntArray

# Ka atlieka: sukuria dvimati n x m masyva sudaryta is nuliu
# Parametrai: n - eiluciu skaicius, m - stulpeliu skaicius
# Grazinamas rezultatas: dvimatis n x m masyvas sudarytas is nuliu
def zerosMatrix(n, m):
    res = []
    for _ in range(n):
        res.append([0 for _ in range(m)])
    return res

# Ka atlieka: sukuria dvimati n x m masyva sudaryta is vienetu
# Parametrai: n - eiluciu skaicius, m - stulpeliu skaicius
# Grazinamas rezultatas: dvimatis n x m masyvas sudarytas is vienetu
def onesMatrix(n, m):
    res = []
    for _ in range(n):
        res.append([1 for _ in range(m)])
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
        bits = toIntArray(col)
        fillCol(G, i, bits, 1)

    return G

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