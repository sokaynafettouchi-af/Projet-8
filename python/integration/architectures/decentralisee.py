"""
Projet 8 - Architecture decentralisee
Controle par agents logiciels en simulation.
"""

import numpy as np


class AgentDrone:

    def __init__(self, identifiant, kp=1.2,
                 kc=0.3, vmax=1.5):

        self.identifiant = identifiant
        self.kp = kp
        self.kc = kc
        self.vmax = vmax

    def calculer_commande(
        self,
        position,
        reference,
        vitesse_ref,
        voisins
    ):

        position = np.asarray(position, dtype=float)
        reference = np.asarray(reference, dtype=float)
        vitesse_ref = np.asarray(vitesse_ref, dtype=float)

        # Erreur locale
        erreur = reference - position

        # Coordination avec les voisins
        correction_formation = np.zeros(3)

        for voisin in voisins:

            position_voisin = voisin["position"]
            reference_voisin = voisin["reference"]

            relative_ref = reference_voisin - reference

            relative_mes = position_voisin - position

            correction_formation += (
                relative_mes - relative_ref
            )

        # Calcul local de la commande
        commande = (
            vitesse_ref
            + self.kp * erreur
            + self.kc * correction_formation
        )

        # Saturation de la vitesse
        norme = np.linalg.norm(commande)

        if norme > self.vmax:
            commande *= self.vmax / norme

        return commande


class ArchitectureDecentralisee:

    def __init__(self, kp=1.2, kc=0.3, vmax=1.5):

        self.agents = [
            AgentDrone(i, kp, kc, vmax)
            for i in range(3)
        ]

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

        # Echanges de donnees simules entre agents
        for i, agent in enumerate(self.agents):

            voisins = []

            for j in range(3):

                if i != j:

                    voisins.append({
                        "identifiant": j,
                        "position": positions[j].copy(),
                        "reference": references[j].copy()
                    })

            # Chaque agent calcule sa propre commande
            commandes[i] = agent.calculer_commande(
                positions[i],
                references[i],
                vitesses_ref[i],
                voisins
            )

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

    controleur = ArchitectureDecentralisee()

    commandes = controleur.calculer_commandes(
        positions, references
    )

    print("Architecture decentralisee")
    print("Commandes calculees :")
    print(commandes)