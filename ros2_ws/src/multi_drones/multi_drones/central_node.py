import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped, Twist
import numpy as np

from .centralisee import ArchitectureCentralisee


class CentralNode(Node):

    def __init__(self):

        super().__init__('central_node')

        self.controleur = ArchitectureCentralisee()

        self.positions = np.zeros((3, 3))
        self.references = np.zeros((3, 3))

        self.poses_recues = [False] * 3
        self.refs_recues = [False] * 3

        self.publishers_cmd = []
        self.subscribers_pose = []
        self.subscribers_ref = []

        for i in range(3):

            nom = f'/drone{i + 1}'

            self.subscribers_pose.append(
                self.create_subscription(
                    PoseStamped,
                    nom + '/pose',
                    lambda msg, j=i: self.recevoir_pose(msg, j),
                    10
                )
            )

            self.subscribers_ref.append(
                self.create_subscription(
                    PoseStamped,
                    nom + '/reference',
                    lambda msg, j=i: self.recevoir_reference(msg, j),
                    10
                )
            )

            self.publishers_cmd.append(
                self.create_publisher(
                    Twist,
                    nom + '/cmd_vel',
                    10
                )
            )

        self.timer = self.create_timer(
            0.01,
            self.calculer_commandes
        )

        self.get_logger().info(
            'Architecture centralisee demarree'
        )

    def recevoir_pose(self, msg, i):

        self.positions[i] = [
            msg.pose.position.x,
            msg.pose.position.y,
            msg.pose.position.z
        ]

        self.poses_recues[i] = True

    def recevoir_reference(self, msg, i):

        self.references[i] = [
            msg.pose.position.x,
            msg.pose.position.y,
            msg.pose.position.z
        ]

        self.refs_recues[i] = True

    def calculer_commandes(self):

        if not all(self.poses_recues):
            return

        if not all(self.refs_recues):
            return

        commandes = self.controleur.calculer_commandes(
            self.positions,
            self.references
        )

        for i in range(3):

            msg = Twist()

            msg.linear.x = float(commandes[i, 0])
            msg.linear.y = float(commandes[i, 1])
            msg.linear.z = float(commandes[i, 2])

            self.publishers_cmd[i].publish(msg)


def main(args=None):

    rclpy.init(args=args)

    node = CentralNode()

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