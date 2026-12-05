from PIL import Image
import matplotlib.pyplot as plt

IMAGE_ONE = "Originalus"
IMAGE_TWO = "BeKodavimoDekodavimo"
IMAGE_THREE = "KoduotasDekoduotas"

images = [
    ("Originalus", f'{IMAGE_ONE}.bmp'),
    ("Be kodavimo ir dekodavimo", f'{IMAGE_TWO}.bmp'),
    ("Koduotas ir dekoduotas",f'{IMAGE_THREE}.bmp')
]

# Ka atlieka: sugeneruoja bitu srauto paveiksliuka
# Parametrai: bits - bitu masyvas, filename - failo pavadinimas i kuri issaugoti paveiksliuka,
# thickness - liniju storis paveiksliukyje (pagal nutylejima lygus 8)
# Grazinamas rezultatas: issaugo paveiksliuka einamojoje direktoryjoje
def bits_to_bmp(bits, filename, thickness = 8):
    width = len(bits) * thickness
    height = 240
    img = Image.new("RGB", (width, height))

    white = (255, 255, 255)
    black = (0, 0 , 0)

    for i, bit in enumerate(bits):
        color = white if bit == '0' else black
        for s in range(thickness):
            for y in range(height):
                img.putpixel((i * thickness + s, y), color)

    img.save(f'{filename}.bmp', format="BMP")

# Ka atlieka: parodo tris paveiksliukus - originalaus bitu vektoriaus; per kanala persiusto;
# uzkoduoto, per kanala persiusto, dekoduoto 
# Parametrai: images - nuotraukos antraste ir ji atitinkantis bmp failas
# Grazinamas rezultatas: -
def showImages(images):
    for title, filename in images:
        img = Image.open(filename)

        fig = plt.figure(num=title)
        fig.set_figheight(3)
        plt.imshow(img)
        plt.title(title)
        plt.axis("off")
    plt.show()