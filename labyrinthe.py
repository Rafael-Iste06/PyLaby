from random import random, randint, randrange
import pyxel
import time

def_ecran = (256, 256)
NB_CASES = 32 #32
dim_lab = (NB_CASES, NB_CASES)
taille_case = (def_ecran[0] // (NB_CASES), def_ecran[1] // (NB_CASES))
derniere_action = 0


pyxel.init(def_ecran[0], def_ecran[1])

def nouvelle_partie():
    global joueur, labyrinthe
    joueur = Joueur(0, 0)
    labyrinthe = fusion_laby()

class Joueur:
    def __init__(self, x, y):
        self.x = x
        self.y = y

joueur = Joueur(0, 0)

def inverser_mur(carte, i, j, num):
    carte[(i, j)][num] = not carte[(i, j)][num]
    if num == 0:
        carte[((i - 1) % dim_lab[0], j)][2] = not carte[((i - 1) % dim_lab[0], j)][2]
    if num == 2:
        carte[((i + 1) % dim_lab[0], j)][0] = not carte[((i + 1) % dim_lab[0], j)][0]
    if num == 1:
        carte[(i, (j - 1) % dim_lab[1])][3] = not carte[(i, (j - 1) % dim_lab[1])][3]
    if num == 3:
        carte[(i, (j + 1) % dim_lab[1])][1] = not carte[(i, (j + 1) % dim_lab[1])][1]

def deplacer_joueur():
    global joueur
    if pyxel.btnp(pyxel.KEY_LEFT) and labyrinthe[(joueur.x, joueur.y)][0]:
        joueur.x = max(0, joueur.x - 1)
    elif pyxel.btnp(pyxel.KEY_RIGHT) and labyrinthe[(joueur.x, joueur.y)][2]:
        joueur.x = min(dim_lab[0] - 1, joueur.x + 1)
    elif pyxel.btnp(pyxel.KEY_UP) and labyrinthe[(joueur.x, joueur.y)][1]:
        joueur.y = max(0, joueur.y - 1)
    elif pyxel.btnp(pyxel.KEY_DOWN) and labyrinthe[(joueur.x, joueur.y)][3]:
        joueur.y = min(dim_lab[1] - 1, joueur.y + 1)


def dessine(laby, joueur):
    pyxel.cls(0)
    for i in range(dim_lab[0]):
        for j in range(dim_lab[1]):
            if (i, j) == (0, 0):
                pyxel.rect(taille_case[0] * i + 1, taille_case[1] * j + 1, taille_case[0] - 2, taille_case[1] - 2, 10)
            elif (i, j) == (dim_lab[0] - 1, dim_lab[1] - 1):
                pyxel.rect(taille_case[0] * i + 1, taille_case[1] * j + 1, taille_case[0] - 2, taille_case[1] - 2, 8)
            else:
                pyxel.rect(taille_case[0] * i + 1, taille_case[1] * j + 1, taille_case[0] - 2, taille_case[1] - 2, 14)
            if laby[(i, j)][0]:
                pyxel.line(taille_case[0] * i, taille_case[1] * j + 1, taille_case[0] * i,
                           taille_case[1] * (j + 1) - 2, 14)
            if laby[(i, j)][2]:
                pyxel.line(taille_case[0] * (i + 1) - 1, taille_case[1] * j + 1, taille_case[0] * (i + 1) - 1,
                           taille_case[1] * (j + 1) - 2, 14)
            if laby[(i, j)][1]:
                pyxel.line(taille_case[0] * i + 1, taille_case[1] * j, taille_case[0] * (i + 1) - 2,
                           taille_case[1] * j, 14)
            if laby[(i, j)][3]:
                pyxel.line(taille_case[0] * i + 1, taille_case[1] * (j + 1) - 1, taille_case[0] * (i + 1) - 2,
                           taille_case[1] * (j + 1) - 1, 14)

    pyxel.rect(joueur.x * taille_case[0] + 1, joueur.y * taille_case[1] + 1,
               taille_case[0] - 2, taille_case[1] - 2, 12)
    pyxel.flip()

def fusion_laby():
    carte = dict()

    for i in range(dim_lab[0]):
        for j in range(dim_lab[1]):
            carte[(i, j)] = [False] * 4 + [i * dim_lab[0] + j]

    cles_dispos = [x for x in range(dim_lab[0] * dim_lab[1])]

    while len(cles_dispos) > 1:
        i = randrange(0, dim_lab[0])
        j = randrange(0, dim_lab[1])
        ordre = sorted([2, 3], key=lambda x: random())
        new = False
        for direction in ordre:
            if direction == 2 and carte[(i, j)][2] == False and carte[(i, j)][-1] != carte[
                ((i + 1) % dim_lab[0], j)][-1] and i < 31:
                a_fusionner = carte[((i + 1) % dim_lab[0], j)][-1]
                inverser_mur(carte, i, j, 2)
                for m in range(dim_lab[0]):
                    for n in range(dim_lab[1]):
                        if carte[(m, n)][-1] == a_fusionner:
                            carte[(m, n)][-1] = carte[(i, j)][-1]
                del (cles_dispos[cles_dispos.index(a_fusionner)])
                new = True
                break
            elif direction == 3 and carte[(i, j)][3] == False and carte[(i, j)][-1] != carte[
                (i, (j + 1) % dim_lab[1])][-1] and j < 31:
                a_fusionner = carte[(i, (j + 1) % dim_lab[1])][-1]
                inverser_mur(carte, i, j, 3)
                for m in range(dim_lab[0]):
                    for n in range(dim_lab[1]):
                        if carte[(m, n)][-1] == a_fusionner:
                            carte[(m, n)][-1] = carte[(i, j)][-1]
                del (cles_dispos[cles_dispos.index(a_fusionner)])
                new = True

    return carte

labyrinthe = fusion_laby()

while True:
    deplacer_joueur()
    dessine(labyrinthe, joueur)

    if joueur.x == dim_lab[0] - 1 and joueur.y == dim_lab[1] - 1:
        nouvelle_partie()

    if pyxel.btnp(pyxel.KEY_Q):
        pyxel.quit()
