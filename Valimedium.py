
import unicodedata

def normalizare(text):
    text = text.strip().lower()
    return "".join(
        c for c in unicodedata.normalize("NFD", text)
        if unicodedata.category(c) != "Mn"
    )

vieti = 3
punctaj = 0

print("======================================")
print("            TREASURE HUNT")
print("======================================")
print("Ai ales categoria de dificultate MEDIE!")
print("Ai 3 vieti si 12 enigme de rezolvat.")
print("Fiecare raspuns corect valoreaza 100 de puncte.")
print("Mult succes, exploratorule!")

etape = [
    {
        "titlu": "ETAPA 1 - Comoara piratului disparut",
        "scenariu": (
            "Ai descoperit o harta veche care apartine "
            "unui pirat legendar. Aceasta te conduce "
            "catre o insula misterioasa, unde se afla "
            "un cufar plin cu monede de aur."
        ),
        "intrebari": [
            ("Ce are dinti, dar nu poate musca?",
             ["pieptene", "pieptenul"]),

            ("Care este rezultatul calculului 7 * 8 + 4?",
             ["60"]),

            ("Ce instrument muzical are clape si corzi?",
             ["pian", "pianul"])
        ],
        "final": "Felicitari! Ai descoperit comoara piratului!"
    },

    {
        "titlu": "ETAPA 2 - Corabia piratului legendar",
        "scenariu": (
            "In interiorul cufarului descoperi o scrisoare "
            "veche care dezvaluie locul corabiei piratului. "
            "Ajungi intr-un golf ascuns, unde gasesti "
            "corabia abandonata. In cabina capitanului "
            "se afla un al doilea cufar."
        ),
        "intrebari": [
            ("Ce instrument are un ac care indica nordul?",
             ["busola", "o busola"]),

            ("Completeaza sirul: 4, 8, 16, 32, ...",
             ["64"]),

            ("Ce are multe gauri, dar poate retine apa?",
             ["burete", "buretele"])
        ],
        "final": (
            "Felicitari! Ai descoperit cufarul secret "
            "al capitanului, plin cu diamante!"
        )
    },

    {
        "titlu": "ETAPA 3 - Camera secreta a corabiei",
        "scenariu": (
            "Printre diamante descoperi o cheie de argint. "
            "Aceasta deschide o trapa ascunsa sub covorul "
            "din cabina capitanului. Cobori in cala "
            "corabiei si gasesti o camera secreta."
        ),
        "intrebari": [
            ("Ce are un ochi, dar nu poate vedea?",
             ["ac", "acul"]),

            ("Pe corabie sunt 8 butoaie cu cate 12 litri "
             "de apa. Cati litri sunt in total?",
             ["96"]),

            ("Ce dispare atunci cand ii rostesti numele?",
             ["tacere", "tacerea"])
        ],
        "final": (
            "Felicitari! Ai descoperit jurnalul capitanului, "
            "care dezvaluie locul celei mai mari comori!"
        )
    },

    {
        "titlu": "ETAPA 4 - Ultima comoara",
        "scenariu": (
            "Citind jurnalul capitanului, descoperi ca "
            "ultima comoara este ascunsa intr-o pestera. "
            "Urmezi indicatiile si ajungi in fata unei "
            "porti de piatra, protejata de trei enigme."
        ),
        "intrebari": [
            ("Ce are orase fara case, paduri fara copaci "
             "si mari fara apa?",
             ["harta", "o harta"]),

            ("Un cufar contine 120 de monede. Daca iei "
             "un sfert dintre ele, cate monede raman?",
             ["90"]),

            ("Cu cat faci mai multi pasi, cu atat lasi "
             "mai multe in urma. Ce sunt?",
             ["urme", "urmele", "urme de pasi"])
        ],
        "final": (
            "Felicitari! Ai descoperit comoara legendara: "
            "aur, diamante si o coroana cu rubine!"
        )
    }
]

for etapa in etape:

    if vieti == 0:
        break

    print("\n======================================")
    print(etapa["titlu"])
    print("======================================")
    print(etapa["scenariu"])
    print("Rezolva urmatoarele trei enigme!")

    for numar, (intrebare, raspunsuri) in enumerate(
        etapa["intrebari"], 1
    ):

        while vieti > 0:

            print("\nIndiciul", numar)
            print(intrebare)

            raspuns = normalizare(input("Raspunsul tau: "))

            if raspuns in raspunsuri:
                punctaj += 100
                print("Corect! +100 de puncte.")
                print("Punctaj:", punctaj)
                break

            else:
                vieti -= 1
                print("Raspuns gresit!")
                print("Vieti ramase:", vieti)

        if vieti == 0:
            break

    if vieti > 0:
        print("\n" + etapa["final"])

print("\n======================================")

if vieti > 0:
    print("FELICITARI, EXPLORATORULE!")
    print("Ai rezolvat toate cele 12 enigme!")
    print("Ai descoperit comoara legendara a piratilor!")
    print("Ai terminat categoria MEDIE cu succes!")

else:
    print("GAME OVER!")
    print("Ai pierdut toate cele 3 vieti.")
    print("Incearca din nou!")

print("Punctaj final:", punctaj, "/ 1200")
print("Vieti ramase:", vieti)
print("Multumim pentru participare!")
print("======================================")
