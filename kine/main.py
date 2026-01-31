""" Simulation de marches aléatoires avec méthode Monte Carlo """
import sys
from tkinter import *
from time import sleep
import random
import math
import matplotlib.pyplot as plt

doRenderTk = True  # choix de faire un rendering Tk ou pas

class Modele(object):
    """ Modele pour simulation de marches aléatoires. """

    def __init__(self, master=None):
        self.init_modele()  # init du modele lui-meme
        # canvas pour le rendering graphique
        self.canvas_size = (600, 600)  # taille du canvas pour le rendering
        if master is not None:  # fenetre de rendering si necessaire
            self.refreshTk = 0.05
            self.waitTk = 1
            self.frame = Frame(master)
            self.frame.pack()
            self.bframe = Frame(self.frame)
            self.bframe.pack(side=TOP)

            # Boutons pour choisir le type de marche
            Button(self.bframe, text="Classique (C)", command=lambda: self.set_type('C')).pack(side=LEFT)
            Button(self.bframe, text="Sans-retour (S)", command=lambda: self.set_type('S')).pack(side=LEFT)
            Button(self.bframe, text="Passage unique (U)", command=lambda: self.set_type('U')).pack(side=LEFT)
            Button(self.bframe, text="Relancer", command=self.relancer).pack(side=LEFT)

            self.gframe = Frame(self.frame, bd=2, relief=RAISED)
            self.g = Canvas(self.gframe, bg='white', width=self.canvas_size[0], height=self.canvas_size[1])
            self.g.pack()
            self.g.bind('<ButtonPress-1>', self.onClick1)  # click 1 (left)
            self.g.bind('<ButtonPress-2>', self.onClick2)  # click 2 (centre)
            self.g.bind('<ButtonPress-3>', self.onClick3)  # click 3 (right)
            self.gframe.pack(side=TOP)
            self.g.delete(ALL)  # clean du canvas
        else:
            self.g = None

    def set_type(self, type_marche):
        """Change le type de marche et relance"""
        self.type_marche = type_marche
        self.relancer()

    def relancer(self):
        """Relance une simulation avec les mêmes paramètres"""
        self.init_modele()
        self.run()

    def onClick2(self, event):
        """ On sleep pendant 1 a 60 secondes proportionnel a x, d'un click centre. """
        sleep(int(60 * event.x // self.canvas_size[0]) + 1)

    def onClick1(self, event):
        """ On ralentie l'affichage d'un % proportionnel a x (i.e. 0 a 100%), d'un click left. """
        self.refreshTk *= 1.0 + event.x / self.canvas_size[0]

    def onClick3(self, event):
        """ On accelere l'affichage d'un % proportionnel a x (i.e. 0 a 100%), d'un click right. """
        self.refreshTk *= 0.5 * event.x / self.canvas_size[0]

    def init_modele(self):
        """Initialisation du modèle"""
        self.nbPas = 50  # nombre de pas de simulation
        self.type_marche = 'C'

        # Position de départ
        self.x = 0
        self.y = 0

        # Historique du chemin
        self.chemin = [(self.x, self.y)]

        # Direction précédente (pour sans-retour)
        self.direction_precedente = None

        # Ensemble des positions visitées (pour passage unique)
        self.positions_visitees = {(self.x, self.y)}

        # Les 4 directions possibles: Nord, Sud, Est, Ouest
        self.directions = {
            'N': (0, 1),
            'S': (0, -1),
            'E': (1, 0),
            'O': (-1, 0)
        }

        # Direction opposée pour chaque direction
        self.direction_opposee = {
            'N': 'S',
            'S': 'N',
            'E': 'O',
            'O': 'E'
        }

    def get_directions_possibles(self):
        """Retourne les directions possibles selon le type de marche"""
        if self.type_marche == 'C':
            # Classique: toutes les directions possibles
            return list(self.directions.keys())

        elif self.type_marche == 'S':
            # Sans-retour: éliminer la direction opposée à la précédente
            directions = list(self.directions.keys())
            if self.direction_precedente is not None:
                direction_interdite = self.direction_opposee[self.direction_precedente]
                directions.remove(direction_interdite)
            return directions

        elif self.type_marche == 'U':
            # Passage unique: seulement les positions non visitées
            directions_valides = []
            for dir_nom, (dx, dy) in self.directions.items():
                nouvelle_pos = (self.x + dx, self.y + dy)
                if nouvelle_pos not in self.positions_visitees:
                    directions_valides.append(dir_nom)
            return directions_valides

        return []

    def update(self):
        """Mise à jour du modèle (un pas de la marche)"""
        directions_possibles = self.get_directions_possibles()

        # Si aucune direction possible (cas U bloqué), on arrête
        if not directions_possibles:
            return False

        # Choisir une direction aléatoire parmi les possibles
        direction_choisie = random.choice(directions_possibles)
        dx, dy = self.directions[direction_choisie]

        # Mettre à jour la position
        self.x += dx
        self.y += dy

        # Ajouter au chemin
        self.chemin.append((self.x, self.y))

        # Mettre à jour la direction précédente
        self.direction_precedente = direction_choisie

        # Ajouter aux positions visitées
        self.positions_visitees.add((self.x, self.y))

        return True

    def render(self, g):
        """Rendering du modèle dans le canvas Tk"""
        if not self.chemin:
            return

        # Trouver les limites pour centrer et scaler le graphique
        xs = [pos[0] for pos in self.chemin]
        ys = [pos[1] for pos in self.chemin]

        min_x, max_x = min(xs), max(xs)
        min_y, max_y = min(ys), max(ys)

        # Marges
        marge = 50
        largeur_disponible = self.canvas_size[0] - 2 * marge
        hauteur_disponible = self.canvas_size[1] - 2 * marge

        # Échelle pour que tout rentre
        plage_x = max_x - min_x if max_x != min_x else 1
        plage_y = max_y - min_y if max_y != min_y else 1

        echelle = min(largeur_disponible / plage_x, hauteur_disponible / plage_y)
        echelle = min(echelle, 20)  # Limiter l'échelle maximale

        def transformer(x, y):
            """Transforme les coordonnées du modèle en coordonnées canvas"""
            canvas_x = marge + (x - min_x) * echelle + (largeur_disponible - plage_x * echelle) / 2
            # Inverser y pour que le haut soit positif
            canvas_y = self.canvas_size[1] - (marge + (y - min_y) * echelle + (hauteur_disponible - plage_y * echelle) / 2)
            return canvas_x, canvas_y

        # Dessiner le chemin
        for i in range(len(self.chemin) - 1):
            x1, y1 = transformer(*self.chemin[i])
            x2, y2 = transformer(*self.chemin[i + 1])

            # Couleur qui s'estompe avec le temps
            intensite = int(255 * (i + 1) / len(self.chemin))
            couleur = f'#{intensite:02x}{intensite:02x}{255:02x}'

            g.create_line(x1, y1, x2, y2, fill=couleur, width=2)

        # Dessiner le point de départ (vert)
        x_depart, y_depart = transformer(*self.chemin[0])
        g.create_oval(x_depart - 5, y_depart - 5, x_depart + 5, y_depart + 5,
                     fill='green', outline='black', width=2)

        # Dessiner le point d'arrivée (rouge)
        x_fin, y_fin = transformer(*self.chemin[-1])
        g.create_oval(x_fin - 5, y_fin - 5, x_fin + 5, y_fin + 5,
                     fill='red', outline='black', width=2)

        # Afficher les informations
        bfont = ('Arial', 12, 'bold')
        type_nom = {'C': 'Classique', 'S': 'Sans-retour', 'U': 'Passage unique'}
        info = f"Type: {type_nom[self.type_marche]} | Pas: {len(self.chemin)-1}/{self.nbPas}"
        g.create_text(10, 10, text=info, font=bfont, fill='black', anchor='nw')

        # Calculer et afficher m (carré de la distance)
        distance_carree = self.chemin[-1][0]**2 + self.chemin[-1][1]**2
        g.create_text(10, 30, text=f"m = {distance_carree}", font=('Arial', 10),
                     fill='black', anchor='nw')

    def run(self):
        """Boucle de simulation de la dynamique"""
        for i in range(self.nbPas):
            # Opérer le système pour un pas
            continuer = self.update()

            # Si bloqué (cas U), arrêter
            if not continuer:
                if self.g is not None:
                    self.g.delete(ALL)
                    self.render(self.g)
                    self.g.update()
                break

            # Rendering tkinter
            if self.g is not None:
                self.g.delete(ALL)
                self.render(self.g)
                self.g.update()
                sleep(self.refreshTk)
                if i == 0:
                    sleep(self.waitTk)  # Attendre pour voir l'état initial

    def calculer_m(self):
        """Calcule m: carré de la distance euclidienne entre départ et arrivée"""
        x_final, y_final = self.chemin[-1]
        return x_final**2 + y_final**2


def simulation_monte_carlo(type_marche, n_pas, n_simulations=1000):
    """
    Effectue n_simulations de marches aléatoires et calcule l'espérance de m.

    Args:
        type_marche: 'C', 'S' ou 'U'
        n_pas: nombre de pas de la marche
        n_simulations: nombre de simulations Monte Carlo

    Returns:
        esperance_m: valeur espérée de m
        liste_m: liste de toutes les valeurs de m
    """
    liste_m = []

    for _ in range(n_simulations):
        # Créer un modèle sans interface graphique
        modele = Modele(master=None)
        modele.nbPas = n_pas
        modele.type_marche = type_marche

        # Exécuter la simulation
        for _ in range(n_pas):
            continuer = modele.update()
            if not continuer:  # Si bloqué (cas U)
                break

        # Calculer m pour cette simulation
        m = modele.calculer_m()
        liste_m.append(m)

    esperance_m = sum(liste_m) / len(liste_m)
    return esperance_m, liste_m


def generer_courbes_validation(n_max=30, n_simulations=1000):
    """
    Génère les courbes de validation (figure 7 de l'article).
    Calcule E[m] en fonction de n pour les trois types de marche.
    """
    print("Génération des courbes de validation...")

    types = ['C', 'S', 'U']
    resultats = {t: [] for t in types}

    for n in range(1, n_max + 1):
        print(f"Calcul pour n = {n}...")
        for type_marche in types:
            esperance, _ = simulation_monte_carlo(type_marche, n, n_simulations)
            resultats[type_marche].append(esperance)

    # Créer le graphique
    plt.figure(figsize=(10, 6))
    n_values = list(range(1, n_max + 1))

    plt.plot(n_values, resultats['C'], 'b-', label='Classique (C)', linewidth=2)
    plt.plot(n_values, resultats['S'], 'r-', label='Sans-retour (S)', linewidth=2)
    plt.plot(n_values, resultats['U'], 'g-', label='Passage unique (U)', linewidth=2)

    # Ajouter la ligne théorique n pour la marche classique
    plt.plot(n_values, n_values, 'b--', alpha=0.5, label='Théorique: y=n')

    plt.xlabel('Nombre de pas (n)', fontsize=12)
    plt.ylabel('E[m] - Espérance du carré de la distance', fontsize=12)
    plt.title('Validation quantitative: E[m] en fonction de n', fontsize=14, fontweight='bold')
    plt.legend(fontsize=10)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    plt.savefig('validation_quantitative.png', dpi=300)
    print("Graphique sauvegardé: validation_quantitative.png")
    plt.show()

    return resultats


def generer_courbes_experimentation(n_max=100, n_simulations=1000):
    """
    Génère les courbes d'expérimentation jusqu'à n=100.
    """
    print("Génération des courbes d'expérimentation (n=1 à 100)...")

    types = ['C', 'S', 'U']
    resultats = {t: [] for t in types}

    for n in range(1, n_max + 1):
        print(f"Calcul pour n = {n}...")
        for type_marche in types:
            esperance, _ = simulation_monte_carlo(type_marche, n, n_simulations)
            resultats[type_marche].append(esperance)

    # Créer le graphique
    plt.figure(figsize=(12, 7))
    n_values = list(range(1, n_max + 1))

    plt.plot(n_values, resultats['C'], 'b-', label='Classique (C)', linewidth=2)
    plt.plot(n_values, resultats['S'], 'r-', label='Sans-retour (S)', linewidth=2)
    plt.plot(n_values, resultats['U'], 'g-', label='Passage unique (U)', linewidth=2)

    # Ajouter la ligne théorique n pour la marche classique
    plt.plot(n_values, n_values, 'b--', alpha=0.5, label='Théorique: y=n')

    plt.xlabel('Nombre de pas (n)', fontsize=12)
    plt.ylabel('E[m] - Espérance du carré de la distance', fontsize=12)
    plt.title('Expérimentation: E[m] en fonction de n (n=1 à 100)', fontsize=14, fontweight='bold')
    plt.legend(fontsize=10)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    plt.savefig('experimentation_n100.png', dpi=300)
    print("Graphique sauvegardé: experimentation_n100.png")
    plt.show()

    return resultats


""" A executer seulement si ce n'est pas un import, mais bien un run du code. """
if __name__ == '__main__':
    # Menu de choix
    print("\n=== Simulation de Marches Aléatoires - Monte Carlo ===")
    print("1. Visualisation graphique (Tkinter)")
    print("2. Validation quantitative (figure 7, n=1 à 30)")
    print("3. Expérimentation (n=1 à 100)")
    print("4. Tout exécuter")

    choix = input("\nVotre choix (1-4): ").strip()

    if choix == '1' or choix == '4':
        # Mode visualisation
        print("\nLancement de la visualisation graphique...")
        print("Utilisez les boutons pour changer de type de marche.")
        print("Click gauche: ralentir | Click droit: accélérer | Click centre: pause")
        root = Tk()
        root.geometry("+0+0")
        root.title("Simulation Marche Aléatoire")
        x = Modele(root)
        x.run()
        root.mainloop()

    if choix == '2' or choix == '4':
        # Validation quantitative
        generer_courbes_validation(n_max=30, n_simulations=1000)

    if choix == '3' or choix == '4':
        # Expérimentation
        generer_courbes_experimentation(n_max=100, n_simulations=1000)