import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch_ros.actions import Node
from launch.launch_description_sources import PythonLaunchDescriptionSource
import os

def generate_launch_description():
    pkg_dir = get_package_share_directory('qbhand_gazebo')
    model_path = os.path.join(pkg_dir, 'models')
    
    # Set Gazebo model path
    os.environ["GAZEBO_MODEL_PATH"] = model_path

    # Start Gazebo
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            os.path.join(get_package_share_directory('gazebo_ros'), 'launch', 'gazebo.launch.py')
        ]),
    )

    # Spawn the entity in Gazebo
    spawn_entity = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=['-entity', 'qbhand',
                  '-file', os.path.join(model_path, 'qbhand', 'model.sdf')],
        output='screen'
    ) 

    return LaunchDescription([
        gazebo,
        spawn_entity,
    ])
