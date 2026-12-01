import os
import sqlite3
from pymongo import MongoClient

from affichage import Affichage
from game_classes import Game, Player, Vague
from vues import OPTIONS_ECRAN_TITRE, VueEcranTitre


def main():
    con = sqlite3.connect("db.db")
    cur = con.cursor()
    game = Game(Player("Joueur", 0, [], []), cur, Vague(cur))

    try:
        while True:
            choix = Affichage.display_vue(
                VueEcranTitre(), len(OPTIONS_ECRAN_TITRE))
            quitter = False
            if choix == 0:
                quitter = game.LaunchGame()
            elif choix == 1:
                quitter = game.LoadGame()
            elif choix == 2:
                game.ShowLeaderboard()
            elif choix == 3 or choix is None:
                quitter = True
            if quitter:
                game.Exit()
    finally:
        con.close()


if __name__ == "__main__":
    main()
