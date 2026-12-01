import time
import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer, CancelResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from smartyard_interfaces.action import TransportBlock
from std_msgs.msg import Bool


class YardAction(Node):

    def __init__(self):
        super().__init__('yard_action')

        self.emergency = False
        self.group = ReentrantCallbackGroup()

        self.subscription = self.create_subscription(
            Bool,
            'emergency_stop_state',
            self.stop_callback,
            10,
            callback_group=self.group
        )

        self.action_server = ActionServer(
            self,
            TransportBlock,
            'transport_block',
            execute_callback=self.execute_callback,
            cancel_callback=self.cancel_callback,
            callback_group=self.group
        )

        self.get_logger().info('Transport Action Server Ready')

    def stop_callback(self, msg):
        self.emergency = msg.data

    def cancel_callback(self, goal_handle):
        return CancelResponse.ACCEPT

    def execute_callback(self, goal_handle):

        block_id = goal_handle.request.block_id
        distance = goal_handle.request.target_distance

        feedback = TransportBlock.Feedback()
        result = TransportBlock.Result()

        self.get_logger().info(
            f'Transporting {block_id}: {distance} m'
        )

        for step in range(1, 11):

            time.sleep(1)

            if goal_handle.is_cancel_requested:
                goal_handle.canceled()
                result.success = False
                result.message = 'Transport canceled'
                return result

            if self.emergency:
                goal_handle.abort()
                result.success = False
                result.message = 'Emergency stop activated'
                return result

            feedback.progress = float(step * 10)
            goal_handle.publish_feedback(feedback)

            self.get_logger().info(
                f'Progress: {feedback.progress:.0f}%'
            )

        goal_handle.succeed()

        result.success = True
        result.message = f'{block_id} transport completed'

        return result


def main(args=None):
    rclpy.init(args=args)
    node = YardAction()
    executor = MultiThreadedExecutor(num_threads=4)
    executor.add_node(node)

    try:
        executor.spin()
    except KeyboardInterrupt:
        pass
    finally:
        executor.shutdown()
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
