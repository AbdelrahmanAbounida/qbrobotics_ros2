from setuptools import find_packages, setup
from glob import glob
import os

package_name = 'qbhand_gazebo'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),

    data_files=[
            ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
            ('share/' + package_name, ['package.xml']),
            (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
            (os.path.join('share', package_name, 'models/qbhand'), glob('models/qbhand/*')),
            (os.path.join('share', package_name, 'config'), glob('config/*')),
            (os.path.join('share', package_name, 'meshes'), glob('meshes/*')),
            (os.path.join('share', package_name, 'rviz'), glob('rviz/*')),
            (os.path.join('share', package_name, 'worlds'), glob('worlds/*')),
            (os.path.join('share', package_name, 'urdf'), glob('urdf/*.xacro')),
            (os.path.join('share', package_name, 'urdf'), glob('urdf/*.urdf')),
            (os.path.join('share', package_name, 'plugin'), glob('plugin.xml')),
        ],

    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='aboneda',
    maintainer_email='abdelrahmanaboneda@gmail.com',
    description='Gazebo simulation for QBRobotics Hand Gripper',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [],
    },
)
