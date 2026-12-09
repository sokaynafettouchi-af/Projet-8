import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped, Twist
import numpy as np

from .decentralisee import AgentDrone


class AgentNode(Node):

    def __init__(self):

        super().__init__('agent_node')

        self.declare_parameter('drone_id', 1)

        self.drone_id = self.get_parameter(
            'drone_id'
        ).value

        if self.drone_id not in [1, 2, 3]:
            raise ValueError('drone_id doit etre 1, 2 ou 3')

        self.i = self.drone_id - 1

        self.agent = AgentDrone(self.i)

        self.positions = np.zeros((3, 3))
        self.references = np.zeros((3, 3))

        self.poses_recues = [False] * 3
        self.refs_recues = [False] * 3

        self.subscribers_pose = []
        self.subscribers_ref = []

        for j in range(3):

            nom = f'/drone{j + 1}'

            self.subscribers_pose.append(
                self.create_subscription(
                    PoseStamped,
                    nom + '/pose',
                    lambda msg, k=j: self.recevoir_pose(msg, k),
                    10
                )
            )

            self.subscribers_ref.append(
                self.create_subscription(
                    PoseStamped,
                    nom + '/reference',
                    lambda msg, k=j: self.recevoir_reference(msg, k),
                    10
                )
            )

        self.publisher_cmd = self.create_publisher(
            Twist,
            f'/drone{self.drone_id}/cmd_vel',
            10
        )

        self.timer = self.create_timer(
            0.01,
            self.calculer_commande
        )

        self.get_logger().info(
            f'Agent simule {self.drone_id} demarre'
        )

    def recevoir_pose(self, msg, j):

        self.positions[j] = [
            msg.pose.position.x,
            msg.pose.position.y,
            msg.pose.position.z
        ]

        self.poses_recues[j] = True

    def recevoir_reference(self, msg, j):

        self.references[j] = [
            msg.pose.position.x,
            msg.pose.position.y,
            msg.pose.position.z
        ]

        self.refs_recues[j] = True

    def calculer_commande(self):

        if not all(self.poses_recues):
            return

        if not all(self.refs_recues):
            return

        voisins = []

        for j in range(3):

            if j != self.i:

                voisins.append({
                    'identifiant': j,
                    'position': self.positions[j].copy(),
                    'reference': self.references[j].copy()
                })

        commande = self.agent.calculer_commande(
            self.positions[self.i],
            self.references[self.i],
            np.zeros(3),
            voisins
        )

        msg = Twist()

        msg.linear.x = float(commande[0])
        msg.linear.y = float(commande[1])
        msg.linear.z = float(commande[2])

        self.publisher_cmd.publish(msg)


def main(args=None):

    rclpy.init(args=args)

    node = AgentNode()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()