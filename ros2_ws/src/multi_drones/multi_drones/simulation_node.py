import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped, Twist
import numpy as np


class SimulationNode(Node):

    def __init__(self):

        super().__init__('simulation_node')

        self.dt = 0.01
        self.temps = 0.0

        self.positions = np.array([
            [-0.45, -0.25, 0.8],
            [0.45, -0.25, 1.2],
            [0.0, 0.5, 1.6]
        ])

        self.positions_initiales = self.positions.copy()

        self.references_finales = np.array([
            [0.8, 0.0, 0.7],
            [-0.4, 0.693, 1.2],
            [-0.4, -0.693, 1.7]
        ])

        self.commandes = np.zeros((3, 3))

        self.pose_publishers = []
        self.ref_publishers = []
        self.cmd_subscribers = []

        for i in range(3):

            nom = f'/drone{i + 1}'

            self.pose_publishers.append(
                self.create_publisher(
                    PoseStamped,
                    nom + '/pose',
                    10
                )
            )

            self.ref_publishers.append(
                self.create_publisher(
                    PoseStamped,
                    nom + '/reference',
                    10
                )
            )

            self.cmd_subscribers.append(
                self.create_subscription(
                    Twist,
                    nom + '/cmd_vel',
                    lambda msg, j=i: self.recevoir_commande(
                        msg, j
                    ),
                    10
                )
            )

        self.timer = self.create_timer(
            self.dt,
            self.simuler
        )

        self.get_logger().info(
            'Simulation multi-drones demarree'
        )

    def recevoir_commande(self, msg, i):

        self.commandes[i] = [
            msg.linear.x,
            msg.linear.y,
            msg.linear.z
        ]

    def calculer_references(self):

        # Mise en formation progressive sur 10 secondes
        s = min(self.temps / 10.0, 1.0)

        alpha = (
            10 * s**3
            - 15 * s**4
            + 6 * s**5
        )

        return (
            self.positions_initiales
            + alpha * (
                self.references_finales
                - self.positions_initiales
            )
        )

    def creer_pose(self, position):

        msg = PoseStamped()

        msg.header.stamp = (
            self.get_clock().now().to_msg()
        )

        msg.header.frame_id = 'vicon'

        msg.pose.position.x = float(position[0])
        msg.pose.position.y = float(position[1])
        msg.pose.position.z = float(position[2])

        msg.pose.orientation.w = 1.0

        return msg

    def simuler(self):

        # Evolution du modele cinematique simule
        self.positions += self.dt * self.commandes

        self.temps += self.dt

        references = self.calculer_references()

        for i in range(3):

            pose = self.creer_pose(
                self.positions[i]
            )

            reference = self.creer_pose(
                references[i]
            )

            self.pose_publishers[i].publish(pose)

            self.ref_publishers[i].publish(reference)


def main(args=None):

    rclpy.init(args=args)

    node = SimulationNode()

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