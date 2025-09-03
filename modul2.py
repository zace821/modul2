import os
os.system("cls")

print(3 + 3)
print(7 - 3)
print(7 * 3)
print(6 / 3)
print(6 ** 3) #6 upphöjt med 3
print(7 //3) #kommer att göra 7 delat med 3 men utat decimal
print(7 % 2) #kommer göra 7 mod 2

x= input("Vad heter du?: ")
y= int(input("Hur gammal är du?: "))

print("Hej "+ x,"du är ", + y, "år gammal")

a= int(input("välj ett heltal: "))
b= int(input("välj ett till heltal: "))
product = a * b
print( a  ,"*",  b , "= ",  product)


x2 = float(input("Hur mycket väger du i kg?: "))

y2 = float(input("Hur lång är du i meter?: "))

z = y2 ** 2

differens = x2 / z

print("Ditt BMI är: ", differens)


z2 = y * 52

print("Och visste du att du är: ", z2," veckor gammal")

omvandlare = float(input("välj antal kg :"))

print("Det är = ", omvandlare * 2.205,"lbs")