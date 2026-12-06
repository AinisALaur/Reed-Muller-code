from Helpers import toIntArray, toStrArray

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
    print("1. Enter a bit stream")
    print("2. Enter text")

    while(True):
        userChoice = input("Input your option: ")
        if(userChoice == '1' or userChoice == '2'):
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