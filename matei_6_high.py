
print("Intri in urmatoarea camera si pe o tablita vezi urmatoarea cerinta iar pe fiecare usa este cate o optiune. Alege optiunea corecta.")
print()
print("Vrei sa stergi un fisier de pe Github din terminal. Ce comanda folosesti?")
print()
print("Optiunea 1 : git pull origin main")
print("Optiunea 2 : git rm (numele fisierului)")
print("Optiunea 3 : git commit -m delete file")
print()

raspuns = input("Alege o usa (1, 2 sau 3): ")

if raspuns == "2":
    print("CORECT!")
else:
    print("GRESIT!")
