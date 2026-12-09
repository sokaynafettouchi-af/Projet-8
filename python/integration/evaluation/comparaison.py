import sys
from pathlib import Path
import numpy as np
import csv
from time import perf_counter

# Acces aux modules du projet
racine = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(racine))

from architectures.centralisee import ArchitectureCentralisee
from architectures.decentralisee import ArchitectureDecentralisee


DT = 0.01
DUREE = 40.0

POSITIONS_INITIALES = np.array([
    [-0.45, -0.25, 0.8],
    [0.45, -0.25, 1.2],
    [0.0, 0.5, 1.6]
])

REFERENCES = np.array([
    [0.8, 0.0, 0.7],
    [-0.4, 0.693, 1.2],
    [-0.4, -0.693, 1.7]
])


def simuler(controleur, nom):

    positions = POSITIONS_INITIALES.copy()

    erreurs = []
    distances = []
    temps_calcul = []
    resultats = []

    for k in range(int(DUREE / DT)):

        t = k * DT

        debut = perf_counter()

        commandes = controleur.calculer_commandes(
            positions,
            REFERENCES
        )

        fin = perf_counter()

        temps_calcul.append(fin - debut)

        # Modele cinematique simplifie
        positions = positions + DT * commandes

        # Erreurs de suivi
        erreur = np.linalg.norm(
            REFERENCES - positions,
            axis=1
        )

        erreur_max = np.max(erreur)

        # Distances entre drones
        d12 = np.linalg.norm(
            positions[0] - positions[1]
        )

        d13 = np.linalg.norm(
            positions[0] - positions[2]
        )

        d23 = np.linalg.norm(
            positions[1] - positions[2]
        )

        distance_min = min(d12, d13, d23)

        erreurs.append(erreur_max)
        distances.append(distance_min)

        resultats.append([
            t + DT,
            *positions.flatten(),
            *commandes.flatten(),
            erreur_max,
            distance_min
        ])

    erreurs = np.array(erreurs)

    # Evaluation apres les 10 premieres secondes
    erreurs_regime = erreurs[int(10 / DT):]

    bilan = {
        "architecture": nom,
        "erreur_max_mm": np.max(erreurs_regime) * 1000,
        "erreur_rms_mm": np.sqrt(
            np.mean(erreurs_regime ** 2)
        ) * 1000,
        "distance_min_m": np.min(distances),
        "temps_calcul_moyen_ms": np.mean(
            temps_calcul
        ) * 1000
    }

    return bilan, resultats


def exporter_csv(nom, resultats):

    dossier = racine / "data"
    dossier.mkdir(exist_ok=True)

    fichier = dossier / f"comparaison_{nom}.csv"

    entetes = [
        "temps",
        "x1", "y1", "z1",
        "x2", "y2", "z2",
        "x3", "y3", "z3",
        "vx1", "vy1", "vz1",
        "vx2", "vy2", "vz2",
        "vx3", "vy3", "vz3",
        "erreur_max",
        "distance_min"
    ]

    with open(fichier, "w", newline="") as f:

        writer = csv.writer(f)
        writer.writerow(entetes)
        writer.writerows(resultats)

    print("Fichier enregistre :", fichier)


def main():

    centralisee = ArchitectureCentralisee()

    decentralisee = ArchitectureDecentralisee()

    bilan_c, donnees_c = simuler(
        centralisee,
        "centralisee"
    )

    bilan_d, donnees_d = simuler(
        decentralisee,
        "decentralisee"
    )

    exporter_csv("centralisee", donnees_c)

    exporter_csv("decentralisee", donnees_d)

    print("\nCOMPARAISON DES ARCHITECTURES")

    for bilan in [bilan_c, bilan_d]:

        print("\nArchitecture :", bilan["architecture"])

        print(
            "Erreur maximale (mm) :",
            bilan["erreur_max_mm"]
        )

        print(
            "Erreur RMS (mm) :",
            bilan["erreur_rms_mm"]
        )

        print(
            "Distance minimale (m) :",
            bilan["distance_min_m"]
        )

        print(
            "Temps moyen de calcul (ms) :",
            bilan["temps_calcul_moyen_ms"]
        )

    ecart = np.max(np.abs(
        np.array(donnees_c) -
        np.array(donnees_d)
    ))

    print("\nEcart maximal entre simulations :", ecart)

    if ecart < 1e-9:

        print("Equivalence nominale verifiee.")

    else:

        print("Difference entre architectures detectee.")


if __name__ == "__main__":
    main()