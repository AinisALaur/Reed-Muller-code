from Helpers import *
from ImageGenerator import *
from UserInput import *
from Decode import *
from Encode import *

# Ka atlieka: leidzia vartotojui ivesti nauja "sugadinta" bitu seka
# Parametrai: bitStream - darbartine bitu seka
# Grazinamas rezultatas: nauja bitu seka
def updateBitStream(bitStream):
    print("Current bit stream: ", ''.join(toStrArray(bitStream)))
    while(True):
        newStream = input("New bit stream:      ")
        if(len(newStream) == len(bitStream) and isCorrectBitStream(newStream)):
            return toIntArray(newStream)
        else:
            print("The lengths don't match!")

userChoice = getUserChoice()

if(userChoice == '1'):
    m = getUserInput()
    c = encodeBitStream(m)
else:
    m = textToBitStream(getUserInputText())
    c = encodeText(m)

p = getPercentageChoice()
c_corrupted = corruptStream(c, p)
m_corrupted = corruptStream(toIntArray(m), p)
errors = getErrors(c, c_corrupted)

print(f"{"Orginal bit stream: ":30}", ''.join(m))
print(f"{"Corrupted original bit stream: ":30}", end="")
highlightErrors(toIntArray(m), m_corrupted)
print(f"{"Encoded bit stream: ":30}", ''.join(toStrArray(c)))
print(f"{"Corrupted encoded bit stream: ":31}", end="")
highlightErrors(c, c_corrupted)
print("Total errors: ", errors)

if(userChoice == '1'):
    changeCorrupted = getChangeBitStreamChoice()
    if(changeCorrupted):
        c_corrupted = updateBitStream(c_corrupted)
        print(f"{"Updated corrupted encoded bit stream: ":31}", end="")
        highlightErrors(c, c_corrupted)

if(userChoice == '1'):
    m1 = decodeBitStream(c_corrupted, len(m))
else:
    m1 = decodeText(c_corrupted)

print("Decoded bit stream: ", m1)

if(userChoice == '2'):
    print("Decoded text: ", bitStreamToText(m1))

bits_to_bmp(m, IMAGE_ONE)
bits_to_bmp(toStrArray(m_corrupted), IMAGE_TWO)
bits_to_bmp(m1, IMAGE_THREE)
showImages(images)