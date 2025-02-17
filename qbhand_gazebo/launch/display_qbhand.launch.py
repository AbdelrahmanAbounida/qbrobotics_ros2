import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch.launch_description_sources import PythonLaunchDescriptionSource

def generate_launch_description():
    # Get the package share directory
    pkg_share = get_package_share_directory('qbhand_gazebo')
    
    # Create the launch configuration variables
    device_id = LaunchConfiguration('device_id', default='1')
    device_type = LaunchConfiguration('device_type', default='qbhand')
    device_name = LaunchConfiguration('device_name', default='qbhand_1')
    robot_name = LaunchConfiguration('robot_name', default='qbhand')
    robot_package = LaunchConfiguration('robot_package', default='qb_hand')
    source_list = LaunchConfiguration('source_list', default='["qbhand_1", "/joint_states"]')
    use_rviz = LaunchConfiguration('use_rviz', default='true')

    # Include the robot_description_bringup launch file
    robot_description_bringup = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_share, 'launch', 'robot_description_bringup.launch.py')
        ),
        launch_arguments={
            'device_name': device_name,
            'robot_name': robot_name,
            'robot_package': robot_package,
            'source_list': source_list, 
            'use_rviz': use_rviz
        }.items()
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            'device_id',
            default_value='1',
            description='The ID of the device [1, 128].'
        ),
        DeclareLaunchArgument(
            'device_type',
            default_value='qbhand',
            description='The type of the device [qbhand, qbmove, ...].'
        ),
        DeclareLaunchArgument(
            'device_name',
            default_value='qbhand_1',
            description='The unique device namespace.'
        ),
        DeclareLaunchArgument(
            'robot_name',
            default_value='qbhand',
            description='The unique robot namespace.'
        ),
        DeclareLaunchArgument(
            'robot_package',
            default_value='qb_hand',
            description='The base package name prefix for the robot configurations.'
        ),
        DeclareLaunchArgument(
            'source_list',
            default_value='["qbhand_1", "/joint_states"]', 
            description='The joint_states source list for the joint_state_publisher.'
        ),
        DeclareLaunchArgument(
            'use_rviz',
            default_value='true',
            description='Choose whether or not to use rviz.'
        ),
        robot_description_bringup
    ])