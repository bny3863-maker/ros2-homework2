import rclpy
from rclpy.node import Node
from smartyard_interfaces.srv import EmergencyStop
from std_msgs.msg import Bool


class YardService(Node):

    def __init__(self):
        super().__init__('yard_service')

        self.stop_publisher = self.create_publisher(
            Bool, 'emergency_stop_state', 10)

        self.service = self.create_service(
            EmergencyStop,
            'emergency_stop',
            self.stop_callback
        )

        self.get_logger().info(
            'Emergency Stop Service Ready')

    def stop_callback(self, request, response):

        msg = Bool()
        msg.data = request.stop
        self.stop_publisher.publish(msg)

        response.success = True

        if request.stop:
            response.message = 'Emergency stop requested'
            self.get_logger().warn(response.message)
        else:
            response.message = 'Emergency stop released'
            self.get_logger().info(response.message)

        return response


def main(args=None):
    rclpy.init(args=args)
    node = YardService()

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
