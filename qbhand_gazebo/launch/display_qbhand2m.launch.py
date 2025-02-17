import os
import launch
import launch_ros.actions
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    qb_device_bringup_path = get_package_share_directory('qb_device_bringup')

    return LaunchDescription([
        # Declare launch arguments
        DeclareLaunchArgument('device_id', default_value='1', description='The ID of the device [1, 128]'),
        DeclareLaunchArgument('device_type', default_value='qbhand2m', description='The type of the device'),
        DeclareLaunchArgument('use_rviz', default_value='true', description='Use RViz visualization'),

        # Compute device name
        launch.actions.SetLaunchConfiguration(
            'device_name', [LaunchConfiguration('device_type'), LaunchConfiguration('device_id')]
        ),

        # Include robot description launch file
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(os.path.join(qb_device_bringup_path, 'launch', 'robot_description_bringup.launch.py')),
            launch_arguments={
                'device_name': LaunchConfiguration('device_name'),
                'robot_name': LaunchConfiguration('device_type'),
                'robot_package': 'qb_hand',
                'source_list': [LaunchConfiguration('device_name') + '/joint_states'],
                'use_rviz': LaunchConfiguration('use_rviz'),
            }.items()
        ),
    ])
