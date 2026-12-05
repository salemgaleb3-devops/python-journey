
## Pillow Image manipulation   ######
## https://pillow.readthedocs.io/en/stable/handbook/tutorial.html

from PIL import Image

# OPEN THE image

myImage = Image.open(r"C:\Users\USER\Pictures\مجلد جديد\1.webp")

# show image

# myImage.show()

# my croped image

# myBox = (400, 400, 900, 900)
# myNewImage = myImage.crop(myBox)
# # show new iamge
#
# myNewImage.show()

## conver image

myConvered = myImage.convert("L")
myConvered.show()