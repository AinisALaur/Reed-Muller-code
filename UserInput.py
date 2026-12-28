from Helpers import toIntArray, toStrArray

# Ka atlieka: patikrina, ar vartotojo ivestis korektiska
# Parametrai: m - vartotojo ivestis
# Grazinamas rezultatas: true arba false reiksme
def isCorrectBitStream(m):
    if(len(m) <= 2):
        return False

    for i in m:
        if(i != '0' and i != '1'):
            return False
    return True

# Ka atlieka: gauna vartotojo ivesti bitu vektoriumi
# Parametrai: nera
# Grazinamas rezultatas: korektiska vartotojo ivestis
def getUserInput():
    while(True):
        msg = input("Enter a bit sequence: ")
        if(isCorrectBitStream(msg)):
            break
        else:
            print("Incorrect format, the input should consist of {0, 1} bits and be atleast 3 bits long!")
    return msg

def isCorrectText(text):
    if(len(text) == 0):
        return False

    for letter in text:
        if not((letter >= 'A' and letter <= 'Z') or (letter >= 'a' and letter <= 'z') or (letter == ' ')):
            return False
        
    return True            

# Ka atlieka: gauna vartotojo ivesti tekstu, pavercia i bitu seka ir ja suskaido po 8 bitus
# Parametrai: nera
# Grazinamas rezultatas: bitu masyvas
def getUserInputText():
    while(True):
        text = input("Enter text (use letter only from the latin alphabet [A-Z a-z]): ")
        if(isCorrectText(text)):
            break
        else:
            print("Invalid format!")
    return text

# Ka atlieka: leidzia vartotojui pasirinkti viena is dvieju programos krypciu, tikrina korektiskuma
# Parametrai: -
# Grazinamas rezultatas: naudototojo pasirinkimas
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

# Ka atlieka: leidzia vartotojui pasirinkti tikimybe bitui
# Parametrai: -
# Grazinamas rezultatas: realus skaicius (tarp 0 ir 1)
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

# Ka atlieka:
# Parametrai:
# Grazinamas rezultatas:
def getChangeBitStreamChoice():
    while(True):
        choice = input("Would you like to change the corrupted bit stream (Y/N)?:").lower()
        if(choice == 'y'):
            return True
        elif(choice == 'n'):
            return False
        else:
            print("Incorrect choice!")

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

# Ka atlieka: 
# Parametrai: 
# Grazinamas rezultatas:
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