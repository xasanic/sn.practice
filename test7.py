email = input(" emailni kiriting : ")

if "@" in email:
    print(" Email qabul qilindi. ")
elif email[-4:] == ".com":
    print(" Email qabul qilindi. ")
else:
    print("email xato")

if " " in email:
    print("Xato")