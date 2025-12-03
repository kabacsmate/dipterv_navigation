from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    # Declare arguments
    declare_map_arg = DeclareLaunchArgument(
        'map',
        description='Path to the map YAML file used by localization'
    )

    map_file = LaunchConfiguration('map')

    my_pkg = FindPackageShare('dipterv_navigation')

    # Load localization launch
    localization_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([my_pkg, 'launch', 'localization_launch.py'])
        ),
        launch_arguments={'map': map_file}.items()
    )

    # Load navigation launch
    navigation_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([my_pkg, 'launch', 'navigation_launch.py'])
        )
    )

    return LaunchDescription([
        declare_map_arg,
        localization_launch,
        navigation_launch,
    ])
