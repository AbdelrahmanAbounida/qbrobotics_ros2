import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess, LogInfo
from launch.substitutions import LaunchConfiguration, Command, PythonExpression
from launch_ros.actions import Node
from launch.conditions import IfCondition
from launch_ros.parameter_descriptions import ParameterValue

def generate_launch_description():
    # Declare launch arguments
    declared_arguments = [
        DeclareLaunchArgument('device_id', default_value='1', description='The ID of the device [1, 128].'),
        DeclareLaunchArgument('device_type', default_value='qbhand', description='The type of the device.'),
        DeclareLaunchArgument('device_name', default_value='qbhand_1', description='The unique device namespace.'),
        DeclareLaunchArgument('robot_name', default_value='qbhand', description='The unique robot namespace.'),
        DeclareLaunchArgument('source_list', default_value='["qbhand_1", "/joint_states"]', description='Source list for joint_state_publisher.'),
        DeclareLaunchArgument('use_rviz', default_value='true', description='Enable RViz.'),
        DeclareLaunchArgument('frequency', default_value='30', description='Joint state publisher frequency.'),
        DeclareLaunchArgument('use_gazebo_gui', default_value='true', description='Enable Gazebo GUI.'),
        DeclareLaunchArgument('world', default_value='empty.world', description='Gazebo world file to load.'),
    ]

    # Launch configurations
    robot_name = LaunchConfiguration('robot_name')
    world_file = LaunchConfiguration('world')
    pkg_share = get_package_share_directory('qbhand_gazebo')

    # Use PythonExpression for file paths
    urdf_file = PythonExpression([
        '"', pkg_share, '/urdf/main.urdf.xacro"'
    ])
    world_path = PythonExpression([
        '"', pkg_share, '/worlds/', world_file, '"'
    ])

    # Parse XACRO file
    robot_description = Command(['xacro ', urdf_file, ' namespace:=', robot_name])

    # Set GAZEBO_PLUGIN_PATH
    plugin_path = os.path.join(pkg_share, 'lib')
    os.environ['GAZEBO_PLUGIN_PATH'] = plugin_path + ':' + os.environ.get('GAZEBO_PLUGIN_PATH', '')

    # Log paths for debugging
    log_urdf_path = LogInfo(msg=['URDF file path: ', urdf_file])
    log_world_path = LogInfo(msg=['Gazebo world file path: ', world_path])
    log_plugin_path = LogInfo(msg=['GAZEBO_PLUGIN_PATH: ', os.environ['GAZEBO_PLUGIN_PATH']])

    # Robot State Publisher Node
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        namespace=robot_name,
        output='screen',
        emulate_tty=True,
        parameters=[{
            'robot_description': ParameterValue(robot_description, value_type=str),
            'use_tf_static': True
        }],
        remappings=[
            ('/tf', [robot_name, '/tf']),
            ('/tf_static', [robot_name, '/tf_static'])
        ]
    )

    # Joint State Publisher Node
    joint_state_publisher = Node(
        package='joint_state_publisher',
        executable='joint_state_publisher',
        name='joint_state_publisher',
        namespace=robot_name,
        output='screen',
        parameters=[{
            'source_list': LaunchConfiguration('source_list'),
            'rate': LaunchConfiguration('frequency')
        }],
        remappings=[
            ('/joint_states', [robot_name, '/joint_states'])
        ]
    )

    # Joint State Publisher GUI Node
    joint_state_publisher_gui = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
        name='joint_state_publisher_gui',
        namespace=robot_name,
        output='screen',
        condition=IfCondition(LaunchConfiguration('use_rviz'))
    )

    # Gazebo server with explicit world file
    gazebo_server = ExecuteProcess(
        cmd=['gzserver', '--verbose', '-s', 'libgazebo_ros_init.so', '-s', 'libgazebo_ros_factory.so', world_path],
        output='screen',
        on_exit=lambda proc: print(f"Gazebo server exited with {proc.returncode}")
    )

    # Gazebo client (GUI)
    gazebo_client = ExecuteProcess(
        cmd=['gzclient', '--verbose'],
        output='screen',
        on_exit=lambda proc: print(f"Gazebo client exited with {proc.returncode}"),
        condition=IfCondition(LaunchConfiguration('use_gazebo_gui'))
    )

    # Spawn robot in Gazebo
    spawn_entity = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=['-entity', robot_name,
                   '-file', urdf_file,
                   '-x', '0', '-y', '0', '-z', '1',
                   '-robot_namespace', robot_name],
        output='screen',
        emulate_tty=True
    )

    return LaunchDescription(declared_arguments + [
        log_urdf_path,
        log_world_path,
        log_plugin_path,
        gazebo_server,
        gazebo_client,
        robot_state_publisher,
        joint_state_publisher,
        joint_state_publisher_gui,
        spawn_entity
    ])
