

import numpy as np


class ArchitectureCentralisee:

    def __init__(self, kp=1.2, kc=0.3, vmax=1.5):
        self.kp = kp
        self.kc = kc
        self.vmax = vmax
        self.n_drones = 3

    def calculer_commandes(
        self, positions, references, vitesses_ref=None
    ):

        positions = np.asarray(positions, dtype=float)
        references = np.asarray(references, dtype=float)

        if positions.shape != (3, 3):
            raise ValueError("Positions attendues : matrice 3x3")

        if references.shape != (3, 3):
            raise ValueError("References attendues : matrice 3x3")

        if vitesses_ref is None:
            vitesses_ref = np.zeros((3, 3))

        vitesses_ref = np.asarray(vitesses_ref, dtype=float)

        commandes = np.zeros((3, 3))

        # Erreurs individuelles
        erreurs = references - positions

        # Calcul centralise des commandes
        for i in range(self.n_drones):

            correction_formation = np.zeros(3)

            for j in range(self.n_drones):

                if i != j:

                    relative_ref = references[j] - references[i]

                    relative_mes = positions[j] - positions[i]

                    correction_formation += (
                        relative_mes - relative_ref
                    )

            commande = (
                vitesses_ref[i]
                + self.kp * erreurs[i]
                + self.kc * correction_formation
            )

            # Saturation de la vitesse
            norme = np.linalg.norm(commande)

            if norme > self.vmax:
                commande *= self.vmax / norme

            commandes[i] = commande

        return commandes


# Test du controleur
if __name__ == "__main__":

    positions = np.array([
        [-0.45, -0.25, 0.8],
        [0.45, -0.25, 1.2],
        [0.0, 0.5, 1.6]
    ])

    references = np.array([
        [0.8, 0.0, 0.7],
        [-0.4, 0.693, 1.2],
        [-0.4, -0.693, 1.7]
    ])

    controleur = ArchitectureCentralisee()

    commandes = controleur.calculer_commandes(
        positions, references
    )

    print("Architecture centralisee")
    print("Commandes calculees :")
    print(commandes)