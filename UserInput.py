from Helpers import toIntArray, toStrArray
from PIL import Image

# Ką atlieka: patikrina, ar vartotojo įvestis korektiška
# Parametrai: m - vartotojo įvestis
# Grąžinamas rezultatas: True arba False reikšmė
def isCorrectBitStream(m):
    if(len(m) <= 2):
        return False

    for i in m:
        if(i != '0' and i != '1'):
            return False
    return True

# Ką atlieka: gauna vartotojo įvestį bitų vektoriumi
# Parametrai: nėra
# Grąžinamas rezultatas: korektiška vartotojo įvestis
def getUserInput():
    while(True):
        msg = input("Enter a bit sequence: ")
        if(isCorrectBitStream(msg)):
            break
        else:
            print("Incorrect format, the input should consist of {0, 1} bits and be atleast 3 bits long!")
    return msg

# Ką atlieka: patikrina, ar vartotojo įvestas tekstas yra korektiškas
# Parametrai: text - vartotojo įvestas tekstas
# Grąžinamas rezultatas: reikšmė True arba False
def isCorrectText(text):
    if(len(text) == 0):
        return False

    for letter in text:
        if not((letter >= 'A' and letter <= 'Z') or (letter >= 'a' and letter <= 'z') or (letter == ' ')):
            return False
        
    return True            

# Ką atlieka: gauna vartotojo įvestį tekstu
# Parametrai: nėra
# Grąžinamas rezultatas: vartotojo įvesta tekstinė eilutė
def getUserInputText():
    while(True):
        text = input("Enter text (use letter only from the latin alphabet [A-Z a-z]): ")
        if(isCorrectText(text)):
            break
        else:
            print("Invalid format!")
    return text

# Ką atlieka: leidžia vartotojui pasirinkti programos kryptį, tikrina korektiškumą
# Parametrai: nėra
# Grąžinamas rezultatas: naudotojo pasirinkimas
def getUserChoice():
    print("Select an option:")
    options = ["Enter a bit stream", "Enter text", "Enter image file name"]

    for i, option in enumerate(options):
        print(f"{i + 1}. {option}")

    while(True):
        userChoice = input("Input your option: ")
        if(userChoice == '1' or userChoice == '2' or userChoice == '3'):
            break
        else:
            print("That option doesnt exist, try again!")

    return userChoice

# Ką atlieka: prašo vartotojo įvesti paveiksliuko failo pavadinimą, kol įvestas failas egzistuoja ir yra paveiksliukas
# Parametrai: nėra
# Grąžinamas rezultatas: korektiškas paveiksliuko failo pavadinimas
def getImageFileName():
    while(True):
        fileName = input("Enter image file name: ")
        try:
            with Image.open(fileName) as img:
                img.verify()
            return fileName
        except FileNotFoundError:
            print("Such file doesn't exist, try again!")
        except:
            print("The file is not an image, try again!")

# Ką atlieka: leidžia vartotojui pasirinkti tikimybę bitui
# Parametrai: nėra
# Grąžinamas rezultatas: realus skaičius (tarp 0 ir 1)
def getPercentageChoice():
    while(True):
        percent = input("Enter percent per bit: ")
        try:
            percent = float(percent)
            if(0 <= percent <= 1):
                return percent
            raise Exception("Incorrect format")
        except:
            print("Incorrect format! The percentage has to be between 0 and 1")

# Ką atlieka: prašo vartotojo įvesties, ar jis norėtų pakeisti esamą bitų srautą
# Parametrai: nėra
# Grąžinamas rezultatas: reikšmė True arba False
def getChangeBitStreamChoice():
    while(True):
        choice = input("Would you like to change the corrupted bit stream (Y/N)?:").lower()
        if(choice == 'y'):
            return True
        elif(choice == 'n'):
            return False
        else:
            print("Incorrect choice!")

# Ką atlieka: leidžia vartotojui įvesti naują "sugadintą" bitų seką
# Parametrai: bitStream - dabartinė bitų seka
# Grąžinamas rezultatas: nauja bitų seka
def updateBitStream(bitStream):
    print("Current bit stream: ", ''.join(toStrArray(bitStream)))
    while(True):
        newStream = input("New bit stream:      ")
        if(len(newStream) == len(bitStream) and isCorrectBitStream(newStream)):
            return toIntArray(newStream)
        else:
            print("The lengths don't match!")

# Ką atlieka: prašo vartotojo įvesties parametrui m RM(1, m)
# Parametrai: nėra
# Grąžinamas rezultatas: korektiškas parametras m
def getParameterM():
    while(True):
        m = input("Enter parameter m for RM(1, m): ")
        try:
            m = int(m)
            if(m >= 2):
                return m
            raise Exception("parameter m has to be larger >= 2")
        except:
            print("Incorrect format! The parameter m has to be an integer")