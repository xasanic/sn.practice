#Yuqoridagilar va bu kodga rlif ishlatishimga togri keldi undan boshqa ilojini topolmadim
raqam = input("Raqamingizni kiriting (+998 dan keyin): ")
 
if len(raqam) != 9:
    print("Xato! 9 ta raqam kiriting.")
else:
    kod = raqam[0:2]
 
    if kod == "90" or kod == "91":
        print("Ucell")
    elif kod == "93" or kod == "94":
        print("Beeline")
    elif kod == "95" or kod == "97":
        print("UZmobile")
    elif kod == "99" or kod == "88":
        print("Mobi uz")
    elif kod == "92":
        print("Nomalum raqam")
    else:
        print("Bu ham nomalum operator")