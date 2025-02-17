import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration

def generate_launch_description():
    # Declare launch arguments
    device_name = LaunchConfiguration('device_name', default='')
    frequency = LaunchConfiguration('frequency', default='100')
    robot_name = LaunchConfiguration('robot_name')
    robot_package = LaunchConfiguration('robot_package')
    source_list = LaunchConfiguration('source_list', default='[joint_states]')
    use_rviz = LaunchConfiguration('use_rviz', default='true')

    # Include load_description_template launch file
    load_description = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            os.path.join(get_package_share_directory('qbhand_gazebo'), 'launch', 
                         'load_description_template.launch.py')
        ]),
        launch_arguments={
            'device_name': device_name,
            'robot_name': robot_name,
            'robot_package': robot_package
        }.items()
    )

    # Include state_publisher_template launch file
    state_publisher = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            os.path.join(get_package_share_directory('qbhand_gazebo'), 'launch', 
                         'state_publisher_template.launch.py')
        ]),
        launch_arguments={
            'frequency': frequency,
            'robot_name': robot_name,
            'robot_package': robot_package,
            'source_list': source_list,
            'use_rviz': use_rviz
        }.items()
    )

    return LaunchDescription([
        DeclareLaunchArgument('device_name', default_value='',
                              description='The unique device name used in the urdf configurations.'),
        DeclareLaunchArgument('frequency', default_value='100',
                              description='The frequency of the two state publishers.'),
        DeclareLaunchArgument('robot_name',
                              description='The unique robot name.'),
        DeclareLaunchArgument('robot_package',
                              description='The base package name prefix for the robot configurations.'),
        DeclareLaunchArgument('source_list', default_value='[joint_states]',
                              description='The joint_states source list for the joint_state_publisher.'),
        DeclareLaunchArgument('use_rviz', default_value='true',
                              description='Choose whether or not to use rviz.'),
        load_description,
        state_publisher
    ])
