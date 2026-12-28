import random
from PIL import Image

# Ka atlieka: pakeicia masyvo elementu duomenu tipa i int
# Parametrai: arr - masyvas
# Grazinamas rezultatas: naujas masyvas su int elementais
def toIntArray(arr):
    return [int(x) for x in arr]

# Ka atlieka: pakeicia masyvo elementu duomenu tipa i string
# Parametrai: arr - masyvas
# Grazinamas rezultatas: naujas masyvas su string elementais
def toStrArray(arr):
    return [str(x) for x in arr]

# Ka atlieka: duota bitu srauta skaido i grupes po 8 ir pavercia i raide
# Parametrai: bitStream - bitu masyvas
# Grazinamas rezultatas: dekoduotas tekstas
def bitStreamToText(bitStream):
    blockSize = 8
    decodedText = ""
    for i in range(len(bitStream) // blockSize):
        block = ''.join(bitStream[blockSize * i: blockSize * (i + 1)])
        decodedText += chr(int(block, 2))
    return decodedText

# Ka atlieka: kiekviena teksto raide pavercia dvejetainiu kodu (po 8 bitus)
# Parametrai: text - originalus tekstas
# Grazinamas rezultatas: bitu masyvas
def textToBitStream(text):
    bitStream = []
    for letter in text:
        [bitStream.append(x) for x in format(ord(letter), '08b')]
    return bitStream

# Ka atlieka: palygina originalia sifruota srauta su sugadintu
# Parametrai: c1 - originalus bitu srautas, c2 - sugadintas bitu sratuas
# Grazinamas rezultatas: nesutampamciu bitu skaicius
def getErrors(c1, c2):
    errors = 0
    for i in range(len(c1)):
        if(c1[i] != c2[i]):
            errors += 1
    return errors

# Ka atlieka: atspausdina "sugadinta" bitu seka ir bitus, kurie nesutampa su uzkoduota seka, pazymi raudonai
# Parametrai: c1 - uzkoduotas bitu srautas, c2 - "sugadintas" uzkoduotas bitu srautas
# Grazinamas rezultatas: -
def highlightErrors(c1, c2):
    RED = "\033[31m"
    RESET = "\033[0m"
    for i in range(len(c2)):
        if(c2[i] != c1[i]):
            print(f'{RED}{c2[i]}{RESET}', end="")
        else:
            print(c2[i], end="")
    print()

# Ka atlieka: duota bitu seka sugadina naudojant tikimybiu masyva ir python random funkcija
# Parametrai: c - bitu masyvas, p - tikimybiu masyvas
# Grazinamas rezultatas: sugadintos bitu sekos masyvas
def corruptStream(c, p):
    c_copy = c.copy()
    for i in range(len(c)):
        x = round(random.random(), 4)
        if(x <= p):
            c_copy[i] = 0 if c_copy[i] == 1 else 1
    return c_copy

#
#
#
def addPadding(msg, padding):
    return list(('0' * padding) + ''.join(msg))


#
#
#
def imageToBits(fileName):
    img = Image.open(fileName).convert("RGB")
    width, height = img.size

    data = img.tobytes()

    bits = ''.join(format(byte, '08b') for byte in data)

    return bits, width, height

#
#
#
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