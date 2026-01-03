from setuptools import setup, find_packages
from glob import glob
import os

package_name = 'simple_drone_control'

setup(
    name='simple_drone_control',
    version='0.0.1',
    packages=find_packages(exclude=['test']),
    data_files=[
        (os.path.join('share', package_name), ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Mathurin Roulier',
    maintainer_email='roulier.mathurin@gmail.com',
    description='ROS2 package providing 3D models and physics properties for simulating drones in a Gazebo environment',
    license='GNU-3.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            # 'node_name = ros2_package_template.node_module:main',
        ],
    },
)