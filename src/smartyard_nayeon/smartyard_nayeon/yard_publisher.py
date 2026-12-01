import rclpy
from rclpy.node import Node
from smartyard_interfaces.msg import YardStatus
import random
from std_msgs.msg import Bool


class YardPublisher(Node):

    def __init__(self):
        super().__init__('yard_publisher')

        self.publisher_ = self.create_publisher(
            YardStatus, 'yard_status', 10)

        self.declare_parameter('safety_distance', 2.0)

        self.manual_stop = False

        self.stop_subscription = self.create_subscription(
            Bool, 'emergency_stop_state',
            self.stop_callback, 10)

        self.timer = self.create_timer(
            1.0, self.publish_status)

        self.get_logger().info('Smart Yard Publisher Started')

    def stop_callback(self, msg):
        self.manual_stop = msg.data

    def publish_status(self):
        msg = YardStatus()

        safety_distance = self.get_parameter(
            'safety_distance').value

        msg.equipment_id = 'Transporter_01'
        msg.distance = round(random.uniform(0.5, 10.0), 2)
        msg.emergency = self.manual_stop or msg.distance < safety_distance

        if msg.emergency:
            msg.speed = 0.0
        else:
            msg.speed = round(random.uniform(0.5, 3.0), 2)

        self.publisher_.publish(msg)

        self.get_logger().info(
            f'Equipment: {msg.equipment_id} | '
            f'Distance: {msg.distance:.2f} m | '
            f'Speed: {msg.speed:.2f} m/s | '
            f'Emergency: {msg.emergency}'
        )


def main(args=None):
    rclpy.init(args=args)
    node = YardPublisher()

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
