import rclpy
from rclpy.node import Node
from smartyard_interfaces.msg import YardStatus


class YardSubscriber(Node):

    def __init__(self):
        super().__init__('yard_subscriber')

        self.subscription = self.create_subscription(
            YardStatus,
            'yard_status',
            self.listener_callback,
            10
        )

        self.get_logger().info('Smart Yard Subscriber Started')

    def listener_callback(self, msg):

        if msg.emergency:
            self.get_logger().warn(
                f'WARNING! Emergency Stop | '
                f'Equipment: {msg.equipment_id} | '
                f'Distance: {msg.distance:.2f} m'
            )

        else:
            self.get_logger().info(
                f'NORMAL | '
                f'Equipment: {msg.equipment_id} | '
                f'Distance: {msg.distance:.2f} m | '
                f'Speed: {msg.speed:.2f} m/s'
            )


def main(args=None):
    rclpy.init(args=args)
    node = YardSubscriber()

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
