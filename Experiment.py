from Helpers import *
from UserInput import *
from Decode import *
from Encode import *

import random
import time
import numpy as np
import matplotlib.pyplot as plt

def generateRandomBitStream(n):
    bitStream = ""
    for _ in range(n):
        x = round(random.random(), 2)
        bitStream += "1" if x <= 0.5 else "0"
    return bitStream

results = []
for i in range(2, 15):
    bitStream = generateRandomBitStream(i)
    # Toliau reikia atsikomentuoti algoritmo dalį, kurios laiką norime pamatuoti
    # 1. Jeigu norime pamatuoti, kiek laiko trunka kodavimas ir dekovadimas:
    start = time.time()
    c = encodeBitStream(bitStream, len(bitStream) - 1)
    m = decodeBitStream(c, len(bitStream))
    end = time.time()

    # 2. Jeigu norime pamatuoti, kiek laiko trunka kodavimas:
    # start = time.time()
    # c = encodeBitStream(bitStream)
    # end = time.time()
    # m = decodeBitStream(c, len(bitStream))

    # 3. Jeigu norime pamatuoti, kiek laiko trunka dekodavimas:
    # c = encodeBitStream(bitStream)
    # start = time.time()
    # m = decodeBitStream(c, len(bitStream))
    # end = time.time()

    results.append(end - start)

lengths = np.arange(2, 15)
print(results)

plt.plot(lengths, results)
plt.title("Dekodavimo laiko priklausomybė nuo bitų srauto ilgio")
plt.xlabel("Bitų srauto ilgis")
plt.ylabel("Laikas (s)")
plt.show()