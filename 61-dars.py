import json

with open("products.JSON","r",encoding="UTF-8") as file:
    maxsulotlar = json.load(file)

menyu = """
Menyuga xush kelibsiz

1) Mevalar
2) Shirinliklar
3) Ichimliklar
4) Ovqatlar
0) chiqish
"""
while True :
    print(menyu)
    producta = input("Menyudan birni tanlang: ")
    if producta == "Meva" or producta== "meva" or producta == "1":
        for index, elem in enumerate(maxsulotlar["Meva"].items(), 1):
            print(f" {elem[0]} -> {elem[1]}-summa")
        break
    elif producta== "Shirinlik" or producta == "shirinlik" or producta == "2":
        for index, elem in enumerate(maxsulotlar["Shirinlik"].items(), 1):
            print(f"{elem[0]} -> {elem[1]}-summa")
        break
    elif producta == "Ichimliklar" or producta == "ichimliklar" or producta == "3":
        for index, elem in enumerate(maxsulotlar["Ichimliklar"].items(), 1):
            print(f" {elem[0]} -> {elem[1]}-summa")
        break
    elif producta == "Ovqat" or producta == "ovqat" or producta == "4":
        for index, elem in enumerate(maxsulotlar["Ovqat"].items(), 1):
            print(f" {elem[0]} -> {elem[1]}-summa")
        break
    elif producta == "0":
        print("Menyudan chiqildi")
        break
    else:
        print("Bu haftada dars yo'q yoki hafta nomi xato kiritildi!\n")
