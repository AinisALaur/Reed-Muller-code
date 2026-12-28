from Helpers import *
# from ImageGenerator import *
from UserInput import *
from Decode import *
from Encode import *
import math

userChoice = getUserChoice()

if(userChoice == '1'):
    msg = getUserInput()
    m = len(msg) - 1
    c = encodeBitStream(msg, m)
else:
    msg = textToBitStream(getUserInputText())
    m = getParameterM()
    padding = math.ceil(len(msg) / (m + 1)) * (m + 1) - len(msg)
    msg = addPadding(msg, padding)
    c = encodeText(msg, m)

n = len(msg)
p = getPercentageChoice()
c_corrupted = corruptStream(c, p)
msg_corrupted = corruptStream(toIntArray(msg), p)
errors = getErrors(c, c_corrupted)

print(f"{"Orginal bit stream: ":30}", ''.join(msg))
print(f"parameter m for RM(1, m) is {m}")
print(f"{"Corrupted original bit stream: ":30}", end="")
highlightErrors(toIntArray(msg), msg_corrupted)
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
    msg1 = decodeBitStream(c_corrupted, m + 1)
else:
    print(f"Decoded text without encoding and decoding: {bitStreamToText(toStrArray(msg_corrupted))}")
    msg1 = decodeText(c_corrupted, m, padding)

print("Decoded bit stream: ", msg1)

if(userChoice == '2'):
    print("Decoded text: ", bitStreamToText(msg1))