from setuptools import setup

package_name = 'sensor_monitor'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='your_name',
    maintainer_email='your_email@example.com',
    description='Simple ROS2 sensor monitoring project',
    license='MIT',
    entry_points={
        'console_scripts': [
            'sensor_publisher = sensor_monitor.sensor_publisher:main',
            'alert_subscriber = sensor_monitor.alert_subscriber:main',
        ],
    },
)
