import random
from PIL import Image

# Ką atlieka: pakeičia masyvo elementų duomenų tipą į int
# Parametrai: arr - masyvas
# Grąžinamas rezultatas: naujas masyvas su int elementais
def toIntArray(arr):
    return [int(x) for x in arr]

# Ką atlieka: pakeičia masyvo elementų duomenų tipą į string
# Parametrai: arr - masyvas
# Grąžinamas rezultatas: naujas masyvas su string elementais
def toStrArray(arr):
    return [str(x) for x in arr]

# Ką atlieka: duotą bitų srautą skaido į grupes po 8 ir paverčia į raidę
# Parametrai: bitStream - bitų masyvas
# Grąžinamas rezultatas: dekoduotas tekstas
def bitStreamToText(bitStream):
    blockSize = 8
    decodedText = ""
    for i in range(len(bitStream) // blockSize):
        block = ''.join(bitStream[blockSize * i: blockSize * (i + 1)])
        decodedText += chr(int(block, 2))
    return decodedText

# Ką atlieka: kiekvieną teksto raidę paverčia dvejetainiu kodu (po 8 bitus)
# Parametrai: text - originalus tekstas
# Grąžinamas rezultatas: bitų masyvas
def textToBitStream(text):
    bitStream = []
    for letter in text:
        [bitStream.append(x) for x in format(ord(letter), '08b')]
    return bitStream

# Ką atlieka: palygina originalų šifruotą srautą su sugadintu
# Parametrai: c1 - originalus bitų srautas, c2 - sugadintas bitų srautas
# Grąžinamas rezultatas: nesutampančių bitų skaičius
def getErrors(c1, c2):
    errors = 0
    for i in range(len(c1)):
        if(c1[i] != c2[i]):
            errors += 1
    return errors

# Ką atlieka: atspausdina "sugadintą" bitų seką ir bitus, kurie nesutampa su užkoduota seka, pažymi raudonai
# Parametrai: c1 - užkoduotas bitų srautas, c2 - "sugadintas" užkoduotas bitų srautas
# Grąžinamas rezultatas: nėra
def highlightErrors(c1, c2):
    RED = "\033[31m"
    RESET = "\033[0m"
    for i in range(len(c2)):
        if(c2[i] != c1[i]):
            print(f'{RED}{c2[i]}{RESET}', end="")
        else:
            print(c2[i], end="")
    print()

# Ką atlieka: duotą bitų seką sugadina, naudojant bito apsivertimo tikimybę ir python random funkciją
# Parametrai: c - bitų masyvas, p - bito apsivertimo tikimybė
# Grąžinamas rezultatas: sugadintos bitų sekos masyvas
def corruptStream(c, p):
    c_copy = c.copy()
    for i in range(len(c)):
        x = round(random.random(), 4)
        if(x <= p):
            c_copy[i] = 0 if c_copy[i] == 1 else 1
    return c_copy

# Ką atlieka: prirašo 0 simbolių prie bitų srauto, kad dalintųsi į lygius blokus
# Parametrai: msg - bitų srautas, padding - kiek prirašyti nulių
# Grąžinamas rezultatas: naujas bitų srautas su papildomais nuliais kaip tekstinė eilutė
def addPadding(msg, padding):
    return list(('0' * padding) + ''.join(msg))

# Ką atlieka: gautą paveikslėlį paverčia į bitų srautą
# Parametrai: fileName - paveiksliuko failo pavadinimas
# Grąžinamas rezultatas: bitų srautas, paveiksliuko ilgis ir aukštis
def imageToBits(fileName):
    img = Image.open(fileName).convert("RGB")
    width, height = img.size
    data = img.tobytes()
    bits = ''.join(format(byte, '08b') for byte in data)
    return bits, width, height

# Ką atlieka: bitų srautą paverčia į paveiksliuką
# Parametrai: bitStream - bitų seka, fileName - naujo paveiksliuko pavadinimas, 
# width - paveiksliuko ilgis, height - paveiksliuko aukštis
# Grąžinamas rezultatas: einamojoje direktorijoje išsaugotas paveiksliukas
def bitsToImage(bitStream, fileName, width, height):
    data = bytes(
        int(bitStream[i:i+8], 2)
        for i in range(0, len(bitStream), 8)
    )

    img = Image.frombytes(
        "RGB",
        (width, height),
        data[:width * height * 3]
    )

    img.save(fileName)