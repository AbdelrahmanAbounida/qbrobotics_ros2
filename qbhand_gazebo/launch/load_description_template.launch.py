# load_description_template.launch.py
import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node

def generate_launch_description():
    # Declare arguments
    robot_name = LaunchConfiguration('robot_name')
    robot_package = LaunchConfiguration('robot_package')
    device_name = LaunchConfiguration('device_name')

    # Get the path to the robot's share directory
    package_share_directory = get_package_share_directory(robot_package.perform(None)) #robot_package needs to be first evaluate the path
    # Create the path to the URDF file
    urdf_path = PathJoinSubstitution([
        package_share_directory,
        'urdf',
        LaunchConfiguration('robot_name'),
        LaunchConfiguration('robot_name').perform(None) + '.urdf.xacro' #robot_name needs to be evaluated here
    ])

    # Create a robot_state_publisher node
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        namespace=LaunchConfiguration('robot_name'),
        output='screen',
        parameters=[{'robot_description': urdf_path}],
        remappings=[
            ('/tf', '/robot_tf'),
            ('/tf_static', '/robot_tf_static')
        ]
    )
    # Define the arguments
    declared_arguments = []
    declared_arguments.append(
        DeclareLaunchArgument(
            'robot_name',
            description='The unique robot name.'
        )
    )
    declared_arguments.append(
        DeclareLaunchArgument(
            'robot_package',
            description='The base package name prefix for the robot configurations.'
        )
    )
    declared_arguments.append(
        DeclareLaunchArgument(
            'device_name',
            default_value='',
            description='The unique device name used in the urdf configurations.'
        )
    )

    return LaunchDescription(declared_arguments + [robot_state_publisher])
