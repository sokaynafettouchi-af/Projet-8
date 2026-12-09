
from dataclasses import dataclass, field
from typing import Dict, List


# ============================================================
# 1. STRUCTURE DES MESURES D'UN DRONE
# ============================================================

@dataclass
class MesureDrone:
    position: List[float]
    valid: bool = True
    lost_frames: int = 0

    def __post_init__(self):
        if len(self.position) != 3:
            raise ValueError(
                "La position doit contenir x, y et z."
            )

        if self.lost_frames < 0:
            raise ValueError(
                "Le nombre de trames perdues doit être positif."
            )


# ============================================================
# 2. PARAMETRES DU CONTROLEUR
# ============================================================

@dataclass
class ParametresControleur:
    type: str = "PID"
    kp: float = 1.2
    ki: float = 0.08
    kd: float = 0.15

    def __post_init__(self):
        if self.type not in ("P", "PI", "PID"):
            raise ValueError(
                "Le contrôleur doit être P, PI ou PID."
            )


# ============================================================
# 3. MESSAGE ENVOYE PAR LA SIMULATION
# ============================================================

@dataclass
class EtatSimulation:
    timestamp: float
    dt: float
    scenario: str
    measurements: Dict[str, MesureDrone]
    controller: ParametresControleur = field(
        default_factory=ParametresControleur
    )
    reference: Dict[str, List[float]] = field(
        default_factory=dict
    )

    def __post_init__(self):
        drones_attendus = {"R1", "R2", "R3"}

        if set(self.measurements.keys()) != drones_attendus:
            raise ValueError(
                "Les mesures doivent concerner R1, R2 et R3."
            )

        if self.dt <= 0:
            raise ValueError(
                "Le pas de simulation doit être positif."
            )


# ============================================================
# 4. COMMANDE CALCULEE POUR UN DRONE
# ============================================================

@dataclass
class CommandeDrone:
    velocity: List[float]

    def __post_init__(self):
        if len(self.velocity) != 3:
            raise ValueError(
                "La vitesse doit contenir vx, vy et vz."
            )


# ============================================================
# 5. MESSAGE DE SORTIE DE L'ARCHITECTURE
# ============================================================

@dataclass
class CommandeSimulation:
    timestamp: float
    architecture: str
    commands: Dict[str, CommandeDrone]

    def __post_init__(self):
        architectures_valides = {
            "centralisee",
            "decentralisee"
        }

        if self.architecture not in architectures_valides:
            raise ValueError(
                "Architecture non reconnue."
            )

        drones_attendus = {"R1", "R2", "R3"}

        if set(self.commands.keys()) != drones_attendus:
            raise ValueError(
                "Les commandes doivent concerner R1, R2 et R3."
            )


# ============================================================
# 6. TEST DE L'INTERFACE COMMUNE
# ============================================================

if __name__ == "__main__":

    mesures = {
        "R1": MesureDrone([0.0, 0.0, 0.7]),
        "R2": MesureDrone([0.0, 0.0, 1.2]),
        "R3": MesureDrone([0.0, 0.0, 1.7])
    }

    controleur = ParametresControleur(
        type="PID",
        kp=1.2,
        ki=0.08,
        kd=0.15
    )

    etat = EtatSimulation(
        timestamp=0.0,
        dt=0.01,
        scenario="circle",
        measurements=mesures,
        controller=controleur
    )

    commandes = {
        "R1": CommandeDrone([0.1, 0.0, 0.0]),
        "R2": CommandeDrone([0.0, 0.1, 0.0]),
        "R3": CommandeDrone([0.0, 0.0, 0.1])
    }

    sortie = CommandeSimulation(
        timestamp=0.0,
        architecture="centralisee",
        commands=commandes
    )

    print("Interface commune : OK")
    print("Scénario :", etat.scenario)
    print("Contrôleur :", etat.controller.type)
    print("Architecture :", sortie.architecture)
    print("Commandes :", sortie.commands)
