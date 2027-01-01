from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    ur_type = LaunchConfiguration("ur_type")
    safety_limits = LaunchConfiguration("safety_limits")
    runtime_config_package = LaunchConfiguration("runtime_config_package")
    controllers_file = LaunchConfiguration("controllers_file")
    description_package = LaunchConfiguration("description_package")
    description_file = LaunchConfiguration("description_file")
    moveit_config_package = LaunchConfiguration("moveit_config_package")
    moveit_config_file = LaunchConfiguration("moveit_config_file")
    prefix = LaunchConfiguration("prefix")
    gazebo_gui = LaunchConfiguration("gazebo_gui")
    world_file = LaunchConfiguration("world_file")
    initial_x = LaunchConfiguration("initial_x")
    initial_y = LaunchConfiguration("initial_y")
    initial_z = LaunchConfiguration("initial_z")

    ur_sim_moveit_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            [
                FindPackageShare("ur_simulation_gz"),
                "/launch/",
                "ur_sim_moveit.launch.py",
            ]
        ),
        launch_arguments={
            "ur_type": ur_type,
            "safety_limits": safety_limits,
            "runtime_config_package": runtime_config_package,
            "controllers_file": controllers_file,
            "description_package": description_package,
            "description_file": description_file,
            "moveit_config_package": moveit_config_package,
            "moveit_config_file": moveit_config_file,
            "prefix": prefix,
            "gazebo_gui": gazebo_gui,
            "world_file": world_file,
            "initial_x": initial_x,
            "initial_y": initial_y,
            "initial_z": initial_z,
        }.items(),
    )

    return LaunchDescription(
        [
            DeclareLaunchArgument(
                "ur_type",
                default_value="ur5",
                choices=["ur5", "ur5e"],
                description="UR5 model to launch.",
            ),
            DeclareLaunchArgument(
                "safety_limits",
                default_value="true",
                description="Enable the safety limits controller.",
            ),
            DeclareLaunchArgument(
                "runtime_config_package",
                default_value="ur_simulation_gz",
                description="Package containing the controller configuration.",
            ),
            DeclareLaunchArgument(
                "controllers_file",
                default_value="ur_controllers.yaml",
                description="Controller configuration YAML file.",
            ),
            DeclareLaunchArgument(
                "description_package",
                default_value="manip_extensions",
                description="Package containing the robot description.",
            ),
            DeclareLaunchArgument(
                "description_file",
                default_value="gripper_one.urdf",
                description="Robot URDF/Xacro description file.",
            ),
            DeclareLaunchArgument(
                "moveit_config_package",
                default_value="ur_moveit_config",
                description="Package containing the MoveIt configuration.",
            ),
            DeclareLaunchArgument(
                "moveit_config_file",
                default_value="ur.srdf.xacro",
                description="MoveIt SRDF/Xacro configuration file.",
            ),
            DeclareLaunchArgument(
                "prefix",
                default_value='""',
                description="Prefix for the robot joint names.",
            ),
            DeclareLaunchArgument(
                "gazebo_gui",
                default_value="true",
                description="Start Gazebo with its GUI.",
            ),
            DeclareLaunchArgument(
                "world_file",
                default_value="empty.sdf",
                description="Gazebo world file.",
            ),
            DeclareLaunchArgument(
                "initial_x",
                default_value="0.0",
                description="Initial UR robot x position.",
            ),
            DeclareLaunchArgument(
                "initial_y",
                default_value="0.0",
                description="Initial UR robot y position.",
            ),
            DeclareLaunchArgument(
                "initial_z",
                default_value="0.0",
                description="Initial UR robot z position.",
            ),
            ur_sim_moveit_launch,
        ]
    )