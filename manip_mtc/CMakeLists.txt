cmake_minimum_required(VERSION 3.8)
project(manip_mtc)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()


# find dependencies
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(moveit_core REQUIRED)
find_package(moveit_ros_planning REQUIRED)
find_package(moveit_ros_planning_interface REQUIRED)
find_package(moveit_task_constructor_core REQUIRED)
find_package(moveit_task_constructor_msgs REQUIRED)
find_package(moveit_task_constructor_visualization REQUIRED)
find_package(moveit_msgs REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(shape_msgs REQUIRED)
find_package(tf2_eigen REQUIRED)
find_package(tf2_geometry_msgs REQUIRED)
find_package(controller_manager_msgs REQUIRED)
find_package(PahoMqttCpp REQUIRED)
find_package(nlohmann_json REQUIRED)
find_package(Eigen3 REQUIRED)

# ─────────────────────────────
# Common dependencies
# ─────────────────────────────
set(COMMON_DEPS
  rclcpp
  moveit_core
  moveit_ros_planning
  moveit_ros_planning_interface
  moveit_task_constructor_core
  moveit_task_constructor_msgs
  moveit_msgs
  geometry_msgs
  visualization_msgs
  shape_msgs
  std_msgs
  tf2_ros
  tf2_eigen
  tf2_geometry_msgs
)

# ─────────────────────────────
# Helper function to reduce repetition
# ─────────────────────────────
function(add_robot_node target source deps)
  add_executable(${target} ${source})
  ament_target_dependencies(${target} ${deps})
endfunction()

# ─────────────────────────────
# Add executables
# ─────────────────────────────

# # MoveIt / MTC based nodes
# add_robot_node(exe_name src/CodeFile.cpp "${COMMON_DEPS}")


# ─────────────────────────────
# Install
# ─────────────────────────────
# install(TARGETS
#   DESTINATION lib/${PROJECT_NAME}
# )

# install(DIRECTORY launch
#   DESTINATION share/${PROJECT_NAME}
# )


if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  set(ament_cmake_copyright_FOUND TRUE)
  set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()
