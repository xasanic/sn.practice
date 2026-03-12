summa = int(input("Omonat summasini kiriting: "))

if summa < 100000:
    foiz = 5
elif summa <= 500000:
    foiz = 7
else:
    foiz = 10

print(f"{foiz}%")