# sensor_monitor/sensor_monitor/sensor_publisher.py
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import random

class SensorPublisher(Node):
    def __init__(self):
        super().__init__('sensor_publisher')
        self.publisher_ = self.create_publisher(Float32, 'temperature', 10)
        self.timer = self.create_timer(1.0, self.publish_temp)
        self.get_logger().info("Sensor Publisher started...")

    def publish_temp(self):
        temp = random.uniform(20.0, 40.0)
        msg = Float32()
        msg.data = temp
        self.publisher_.publish(msg)
        self.get_logger().info(f'Published temperature: {temp:.2f} °C')

def main(args=None):
    rclpy.init(args=args)
    node = SensorPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
