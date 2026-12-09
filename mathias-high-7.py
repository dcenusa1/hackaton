import unicodedata


def normalize_input(text):
    text = " ".join(text.casefold().split())
    return "".join(
        character
        for character in unicodedata.normalize("NFD", text)
        if not unicodedata.combining(character)
    )


show_intro = True

while True:
    if show_intro:
        print("============================================")
        print("")
        print("Ai intrat in următoarea cameră.")
        print(" In fața ta sunt 3 uși: ")
        print("Una care te duce în camera următoare,")
        print(" alta care te duce la Polul Nord,")
        print(" iar alta care te duce in mijlocol pământului.")
        print("Pe cele trei uși sunt niște semne.")
    print("")
    print("Pe ușa din dreapta este un simbolul focului,")
    print("pe cea din stânga este o busola,")
    print("si pe ușa din mijloc este o săgeată.")
    print("Alege o ușa, dar fii atent, semnele pot să te ducă in eroare!")
    print("pentru a alege usa din stanga scrie 1")
    print("pentru a alege usa din dreapta scrie 2")
    print("pentru a alege usa din mijloc scrie 3") 
    print("")
    if show_intro:
        print("============================================")
        show_intro = False

    alegere = normalize_input(input("ce usa alegi:"))

    if alegere == "1":
        print("Ai ales ușa din stânga, busola te duce la Polul Nord.")
        print("Bine ca tocmai ca trecea pe acolo un om cu o sanie. El sa oprit sa te ia cu el inapoi in camera cu usi, dar a trebuit sa ii dai $27 pe kilometru pentru a te duce inapoi, iar pana la camera cu usi sunt 59 de kilometri1.")
        cost_transport = 27 * 59
        transport = normalize_input(input("Cât te costă transportul? ")).replace(" ", "")
        if transport == "$" + str(cost_transport):
            print("Ai platit corect, omul te-a dus inapoi in camera cu usi.")
            continue
        else:
            print("Ai platit gresit, omul te-a lasat in mijlocul drumului si a plecat.")
            print("Ai pierdut jocul.")
            break
    elif alegere == "2":
        print("Ai ales ușa din dreapta, simbolul focului te duce in mijlocul pământului.")
        print("Un duh tocmai a ajuns acolo si te intreaba daca vrei sa te ajute sa iesi de acolo, dar pentru asta trebuie sa ii dai 3 pietre pretioase pentru fiecare minut care ii dureaza sa te scoata de acolo. Duhul spune ca te poate scoate in 15 minute.")
        cost_pietre = 3 * 15
        pietre = normalize_input(input("Câte pietre pretioase ii dai duhului? ")).replace(" ", "")
        if int(pietre) == cost_pietre:
            print("Ai dat corect, duhului i-a luat 15 minute sa te scoata de acolo.")
            print("Ai iesit din mijlocul pământului si te-ai intors in camera cu usi.")
            continue
        else:
            print("Ai dat gresit, duhului i-a luat 15 minute sa te scoata de acolo, dar tu nu i-ai dat destule pietre pretioase.")
            print("Duhul s-a enervat si te-a duce la loc in mijlocul pământului.")
            print("Ai pierdut jocul.")
            break
    elif alegere == "3":
        print("Ai ales ușa din mijloc, săgeata te duce in camera următoare.")
        print("Felicitări, ai ales usa correcta! Acuma mai trebuie sa raspunzi doar la o singura întrebare pentru a câștiga jocul.")
        raspuns = normalize_input(input("Care este cel mai înalt munte din România? "))
        if raspuns == normalize_input("Muntele Moldoveanu"):
            print("Felicitări, ai răspuns corect! Ai trecut la următoarea cameră.")
            break
        else:
            print("Ai răspuns greșit! Ai pierdut jocul.")
            print("Răspunsul corect este Muntele Moldoveanu.")
            break