print("Bienvenue dans mon jeu")
nombre_secret=7
essai=0
essais=0

while essai !=nombre_secret:
        essai = int(input("Devine un nombre entre 1 et 10 : "))
        essais+=1
        print("Tu as entré :", essai)

        if essai < nombre_secret:
            print("C'est plus haut 👆")
        elif essai > nombre_secret:
            print("C'est plus bas 👇")
        else:
            print(f"Bravo 🎉 Tu as trouvé le nombre {nombre_secret} en {essais} essais !")
            input("Appuie sur Entrée pour quitter...")
