# state_publisher_template.launch.py
import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch.conditions import IfCondition

def generate_launch_description():
    # Declare launch arguments with default values
    declared_arguments = []
    declared_arguments.append(
        DeclareLaunchArgument(
            'frequency',
            default_value='30',
            description='The frequency of the joint_state_publisher.'
        )
    )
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
            'source_list',
            default_value='["joint_states"]',
            description='The joint_states source list for the joint_state_publisher.'
        )
    )
    declared_arguments.append(
        DeclareLaunchArgument(
            'use_rviz',
            default_value='false',
            description='Choose whether or not to use rviz.'
        )
    )

    # Get the launch configuration variables
    frequency = LaunchConfiguration('frequency')
    robot_name = LaunchConfiguration('robot_name')
    robot_package = LaunchConfiguration('robot_package')
    source_list = LaunchConfiguration('source_list')
    use_rviz = LaunchConfiguration('use_rviz')

    # Get the package share directory
    package_share_directory = get_package_share_directory(robot_package.perform(None)) #evaluate robot_package

    # Correct the xacro file path handling using PathJoinSubstitution
    urdf_path = PathJoinSubstitution([
        package_share_directory,
        'urdf',
        robot_name,
        robot_name.perform(None) + '.urdf.xacro' #evaluate robot_name
    ])

    # Launch the robot_state_publisher node
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        namespace=robot_name,
        output='screen',
        parameters=[{'robot_description': urdf_path}],
        remappings=[
            ('/tf', '/' + robot_name.perform(None) + '/tf'), #evaluate robot_name
            ('/tf_static', '/' + robot_name.perform(None) + '/tf_static') #evaluate robot_name
        ]
    )

    # Launch the joint_state_publisher node
    joint_state_publisher = Node(
        package='joint_state_publisher',
        executable='joint_state_publisher',
        name='joint_state_publisher',
        namespace=robot_name,
        output='screen',
        remappings=[
            ('/joint_states', '/' + robot_name.perform(None) + '/joint_states') #evaluate robot_name
        ]
    )

    # Launch the joint_state_publisher_gui node
    joint_state_publisher_gui = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
        name='joint_state_publisher_gui',
        namespace=robot_name,
        output='screen',
        condition=IfCondition(use_rviz)
    )

    # Define the list of actions to perform
    actions = declared_arguments + [
        robot_state_publisher,
        joint_state_publisher,
        joint_state_publisher_gui
    ]

    return LaunchDescription(actions)
