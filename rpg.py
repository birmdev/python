import random

ennemis = {"GobelinNiv1": 10, "GobelinNiv2": 20,
           "GobelinNiv3": 30, "GobelinNiv4": 40}

Joueur1 = input('Quel est votre nom?')
print(f'Bonjour {Joueur1}')
Niveau = 0
Joueur1HP = 50
GobelinMort = 0
PointsWin = 50

ChanceFuite = 60
Joueur1_Attaque = 20

while Joueur1HP > 0:
    Niveau += 1
    Joueur1HP += 100 * Niveau

    if GobelinMort == 1:
        Joueur1HP += PointsWin
    else:
        pass

    NomGobelin, Gobelin_Attaque = random.choice(list(ennemis.items()))
    GobelinHP = 100 * Niveau
    print(f'Vous êtes au Niveau {Niveau}. Vous disposez de {Joueur1HP} HP.')
    print(f'Vous rencontrez {NomGobelin} qui a {GobelinHP} HP.')

    while Joueur1HP > 0 and GobelinHP > 0:
        choixUtil = int(
            input('Que décidez-vous? \n1- Attaquer \n2- Fuir (60pc de chance) \n3- Quitter le jeu'))

        if choixUtil == 1:
            GobelinHP -= Joueur1_Attaque
            if GobelinHP <= 0:
                print(
                    f'Vous attaquez! Le Gobelin est mort! Vous gagnez {PointsWin} HP.')
                GobelinMort = 1
            else:
                print(
                    f'Vous attaquez! Le Gobelin n\'a plus que {GobelinHP} HP.')
                Joueur1HP -= Gobelin_Attaque
                if Joueur1HP <= 0:
                    print(f'Perdu! Le Gobelin vous a tué!')
                else:
                    print(
                        f'Le Gobelin contre-attaque! Vous perdez {Gobelin_Attaque} HP. Il vous reste {Joueur1HP} HP.')
        elif choixUtil == 2:
            x = random.randint(0, 100)
            if x > ChanceFuite:
                print(f'Vous avez réussi à fuire!')
            else:
                Joueur1HP -= Gobelin_Attaque
                if Joueur1HP <= 0:
                    print(f'Perdu! Le Gobelin vous a tué!')
                else:
                    print(
                        f'Le Gobelin vous a attaqué! Vous perdez {Gobelin_Attaque} HP. Il vous reste {Joueur1HP} HP.')
        else:
            quit()
