from setuptools import find_packages, setup

package_name = 'smartyard_nayeon'

setup(
    name=package_name,
    version='0.0.1',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
         ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Baek Nayeon',
    maintainer_email='bny3863@example.com',
    description='ROS2 Smart Yard Transport System',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'yard_publisher = smartyard_nayeon.yard_publisher:main',
            'yard_subscriber = smartyard_nayeon.yard_subscriber:main',
            'yard_service = smartyard_nayeon.yard_service:main',
            'yard_action = smartyard_nayeon.yard_action:main',
        ],
    },
)
