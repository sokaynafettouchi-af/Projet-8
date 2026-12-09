
# Interface ROS 2 – Projet 8

## 1. Identification

- Package : multi_drones
- Version : 0.0.1
- Middleware : ROS 2 Lyrical
- Date de référence : 09/12/2026

## 2. Nœuds ROS 2

| Nœud | Fonction |
|---|---|
| simulation_node | Simulation cinématique et publication des références |
| central_node | Calcul centralisé des trois commandes |
| agent_1 | Calcul local de la commande du drone 1 |
| agent_2 | Calcul local de la commande du drone 2 |
| agent_3 | Calcul local de la commande du drone 3 |

Les architectures centralisée et décentralisée sont exécutées
séparément.

## 3. Interface des topics

| Topic | Type de message |
|---|---|
| /drone1/pose | geometry_msgs/msg/PoseStamped |
| /drone2/pose | geometry_msgs/msg/PoseStamped |
| /drone3/pose | geometry_msgs/msg/PoseStamped |
| /drone1/reference | geometry_msgs/msg/PoseStamped |
| /drone2/reference | geometry_msgs/msg/PoseStamped |
| /drone3/reference | geometry_msgs/msg/PoseStamped |
| /drone1/cmd_vel | geometry_msgs/msg/Twist |
| /drone2/cmd_vel | geometry_msgs/msg/Twist |
| /drone3/cmd_vel | geometry_msgs/msg/Twist |

## 4. Convention des données

- Repère de simulation : vicon.
- Positions : mètres.
- Vitesses linéaires simulées : mètres par seconde.
- Orientation : quaternion identité.
- Horodatage des poses : horloge ROS 2.
- Fréquence nominale : 100 Hz.
- Profondeur des files QoS : 10.

## 5. Architecture centralisée

Le nœud central_node :

- Souscrit aux trois topics de position.
- Souscrit aux trois topics de référence.
- Publie les trois commandes de vitesse.

## 6. Architecture décentralisée

Chaque instance de agent_node :

- Possède un paramètre drone_id compris entre 1 et 3.
- Souscrit aux positions et références des trois drones.
- Calcule uniquement sa propre commande.
- Publie sur le topic cmd_vel correspondant à son identifiant.

## 7. Nœud de simulation

Le nœud simulation_node publie les positions et les références
des trois drones et reçoit leurs commandes.

Les positions évoluent selon un modèle cinématique discret.

## 8. Enregistrement des données

Les données sont enregistrées avec rosbag2 au format MCAP.

Les neuf topics principaux sont présents dans les deux
enregistrements de la campagne du 9 décembre 2026.

## 9. Périmètre de l'interface

Cette interface décrit la version utilisée pour la campagne
de simulation ROS 2. Elle ne constitue pas une interface
de pilotage de drones physiques.
