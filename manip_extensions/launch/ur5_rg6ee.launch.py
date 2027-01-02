from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    ur_type = LaunchConfiguration("ur_type")
    safety_limits = LaunchConfiguration("safety_limits")
    gazebo_gui = LaunchConfiguration("gazebo_gui")
    initial_x = LaunchConfiguration("initial_x")
    initial_y = LaunchConfiguration("initial_y")
    initial_z = LaunchConfiguration("initial_z")
    description_file = PathJoinSubstitution(
        [FindPackageShare("manip_extensions"), "urdf", "ur5_rg6ee.urdf"]
    )
    world_file = PathJoinSubstitution(
        [FindPackageShare("manip_bringup"), "worlds", "ur5_table_shelf_world.sdf"]
    )

    ur5_bringup_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            [
                FindPackageShare("manip_bringup"),
                "/launch/",
                "ur5_bringup.launch.py",
            ]
        ),
        launch_arguments={
            "ur_type": ur_type,
            "safety_limits": safety_limits,
            "gazebo_gui": gazebo_gui,
            "world_file": world_file,
            "initial_x": initial_x,
            "initial_y": initial_y,
            "initial_z": initial_z,
            "description_package": "ur_description",
            "description_file": description_file,
        }.items(),
    )

    return LaunchDescription(
        [
            DeclareLaunchArgument(
                "ur_type",
                default_value="ur5",
                choices=["ur5", "ur5e"],
                description="UR model to launch.",
            ),
            DeclareLaunchArgument(
                "safety_limits",
                default_value="true",
                description="Enable the safety limits controller.",
            ),
            DeclareLaunchArgument(
                "gazebo_gui",
                default_value="true",
                description="Start Gazebo with its GUI.",
            ),
            DeclareLaunchArgument(
                "initial_x",
                default_value="0.0",
                description="Robot x position on the table.",
            ),
            DeclareLaunchArgument(
                "initial_y",
                default_value="0.0",
                description="Robot y position on the table.",
            ),
            DeclareLaunchArgument(
                "initial_z",
                default_value="0.8",
                description="Robot base z position; the table top is at 0.8 m.",
            ),
            ur5_bringup_launch,
        ]
    )
