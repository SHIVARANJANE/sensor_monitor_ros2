# sensor_monitor/sensor_monitor/alert_subscriber.py
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class AlertSubscriber(Node):
    def __init__(self):
        super().__init__('alert_subscriber')
        self.subscription = self.create_subscription(
            Float32, 'temperature', self.listener_callback, 10)
        self.get_logger().info("Alert Subscriber started...")

    def listener_callback(self, msg):
        temp = msg.data
        if temp > 35.0:
            self.get_logger().warn(f"⚠️ High temperature detected: {temp:.2f} °C")
        else:
            self.get_logger().info(f"Temperature normal: {temp:.2f} °C")

def main(args=None):
    rclpy.init(args=args)
    node = AlertSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
