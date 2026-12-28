# qb SoftHand — ROS 2

<p align="center">
  <img src="https://raw.githubusercontent.com/AbdelrahmanAbounida/qbrobotics_ros2/docs/readme-usage-demo/assets/qbhand-demo.gif" alt="qb SoftHand mounted on a robotic arm" width="650" />
</p>

<p align="center">
  ROS 2 workspace for qbrobotics qb SoftHand device control, visualization, and Gazebo experiments.
</p>

> **Project status:** Research/integration workspace, not an official qbrobotics release. The demo above is a still image; see the [project documentation](https://qbroboticsros2.mintlify.app/introduction) for a video demonstration.

## Overview

This repository brings together packages for the **qb SoftHand** and **qb SoftHand 2 Motors**, including the underlying device interfaces, ROS 2 control integration, robot descriptions, and a separate `qbhand_gazebo` simulation package. See the [companion documentation source](https://github.com/AbdelrahmanAbounida/qbrobotics-ros2-docs) and the [published guide](https://qbroboticsros2.mintlify.app/introduction).

| Directory | Purpose |
| --- | --- |
| `qbhand-ros/` | qb SoftHand descriptions, hardware/control integration and launch files |
| `qbdevice-ros/` | Shared qbrobotics device drivers, messages and control components |
| `qbhand_gazebo/` | Custom Gazebo models, worlds, URDF and launch files |
| `gz_ros2_control/` | Gazebo/ROS 2 control components |
| `gazebo-utils/` | Simulation utilities |
| `rosidl_defaults/` | ROS interface support |

## Requirements

- Ubuntu/Linux with **ROS 2 Humble** (the qbhand upstream instructions target Humble).
- `colcon`, `rosdep` and a sourced ROS 2 installation.
- For real hardware: a compatible qb SoftHand, its power/USB connection and serial-port access.
- For simulation: the Gazebo dependencies required by the selected launch file.

> The steps below reflect the packages and upstream instructions in this repository. They have not been independently tested on a clean machine; additional dependencies may be needed. Some simulation files invoke **Gazebo Classic** (`gzserver`/`gzclient`), while this workspace also contains `gz_ros2_control`; don't assume they are interchangeable.

## Installation

This repository contains package folders directly at its root. Clone it **into your ROS 2 workspace's `src` directory**:

```bash
source /opt/ros/humble/setup.bash
mkdir -p ~/qbrobotics_ws/src
cd ~/qbrobotics_ws/src
git clone https://github.com/AbdelrahmanAbounida/qbrobotics_ros2.git
cd qbrobotics_ros2
git submodule update --init --recursive
```

Install any resolvable dependencies and build:

```bash
cd ~/qbrobotics_ws
rosdep update
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install
source install/setup.bash
```

> **Build note:** The repository combines upstream and experimental packages; a full workspace build can require additional system dependencies or version adjustments. Check the first `colcon` error, resolve missing dependencies, and rebuild. For upstream source-only installation of the device packages, see [qbhand-ros/README.md](qbhand-ros/README.md).

## Usage: real qb SoftHand

1. Connect the hand according to its hardware manual. To grant your user access to serial devices (once), run:

   ```bash
   sudo usermod -aG dialout "$USER"
   ```

   Log out and back in for the new group membership to apply.

2. In a terminal, source ROS 2 and the workspace, then launch the **single-motor qb SoftHand** (change `device_id` to match your device):

   ```bash
   source /opt/ros/humble/setup.bash
   source ~/qbrobotics_ws/install/setup.bash
   ros2 launch qb_hand_description bringup_qbhand.launch standalone:=true device_id:=1 use_gui:=true
   ```

   For **qb SoftHand 2 Motors**, use `bringup_qbhand2m.launch` instead.

3. In the GUI, select the controller manager and hand controller, enable control and move the joint slider to open/close the hand. For the single-motor hand, the closure command ranges from **0 (open)** to **1 (closed)**.

By default, motor activation is not forced at startup. Only activate/move the real device when the area is clear and the hand is safely mounted. The launch options include `activate_on_initialization`, `use_rviz`, and `use_gui`.

### Waypoint control

First start the appropriate hand bringup launch file as above. In a **second** sourced terminal, run:

```bash
ros2 launch qb_hand_ros2_control qbhand_waypoints_publisher.launch.py device_id:=1
```

For the two-motor variant use `qbhand2m_waypoints_publisher.launch.py`. Customize trajectories in `qbhand-ros/qb_hand_ros2_control/config/` before running repeated motions. The device controller also exposes joint trajectory interfaces for application-level control; see [upstream usage and controller details](qbhand-ros/README.md#usage).

## Visualization and simulation

To display the hand's description using the included launch file:

```bash
source ~/qbrobotics_ws/install/setup.bash
ros2 launch qbhand_gazebo display_qbhand.launch.py
```

To try the repository's Gazebo Classic entry point (requires `gazebo_ros`, `gzserver` and `gzclient`):

```bash
ros2 launch qbhand_gazebo main.launch.py
```

The simulation launch files are experimental and may need environment-specific fixes; this is **not** a guarantee that physics simulation or `ros2_control` works out of the box.

## Troubleshooting

- **Package not found:** Source `/opt/ros/humble/setup.bash` and `~/qbrobotics_ws/install/setup.bash`; verify the package was built with `ros2 pkg list`.
- **Serial permission denied:** Check membership in `dialout`, then log out/in and reconnect the device.
- **No device detected:** Confirm cabling/power and the correct `device_id`. Avoid commanding motors until the device is ready.
- **Missing ROS dependencies:** Run `rosdep install --from-paths src --ignore-src -r -y` from the workspace root, then inspect the reported package.
- **Gazebo launch fails:** Check which Gazebo version is installed; `main.launch.py` invokes Gazebo Classic binaries.

## More information

- [Full project guide](https://qbroboticsros2.mintlify.app/introduction)
- [Documentation repository](https://github.com/AbdelrahmanAbounida/qbrobotics-ros2-docs)
- [Upstream qbhand ROS 2 usage](qbhand-ros/README.md)
- [Upstream device drivers](qbdevice-ros/README.md)
- [ROS 2 Humble documentation](https://docs.ros.org/en/humble/)

## Credits

The qb SoftHand, qb device software and related ROS packages originate from **qbrobotics**. This repository collects those components and project-specific ROS 2/Gazebo work; check the individual package directories for licensing and upstream attribution.
