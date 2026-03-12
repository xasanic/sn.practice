t1 = int(input("1 chi tomoni kiritng"))
t2 = int(input("2 chi tomoni kiritng"))
t3 = int(input("3 chi tomoni kiritng"))

if t1 == t2 == t3:
    print("Teng tomonli uchburchak")
elif t1 == t2 or t2 == t3 or t3 == t1:
    print(" Teng yonli ")
else:
    print("TUrli tomooli")