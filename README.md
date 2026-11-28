# Unitree Go2 – ROS 2 Simulation (Gazebo + RViz + Lidar)

![ROS 2](https://img.shields.io/badge/ROS_2-Gazebo_Sim-22314E?logo=ros&logoColor=white)
![Robot](https://img.shields.io/badge/Robot-Unitree_Go2-ff5a1f)
![Status](https://img.shields.io/badge/status-work_in_progress-yellow)

Simulation of the **Unitree Go2** quadruped robot in a **Gazebo Sim** warehouse, controlled through **ROS 2** and monitored in **RViz** with a live **Lidar point cloud**.

Personal robotics project, started in September 2026 and still under active development.

<p align="center">
  <img src="images/sim-gazebo-rviz-split.png" alt="Gazebo warehouse on the left, RViz Lidar point cloud on the right" width="100%">
</p>

<!-- Demo video: add the link to your LinkedIn post here -->

---

## Table of contents

1. [Features](#features)
2. [Screenshots](#screenshots)
3. [The robot](#the-robot)
4. [Architecture](#architecture)
5. [Getting started](#getting-started)
6. [Controlling the robot](#controlling-the-robot)
7. [Roadmap](#roadmap)
8. [Author](#author)

---

## Features

- Unitree Go2 model spawned in Gazebo Sim, in a simple test world and in a realistic **warehouse** (shelves, pallets, pallet jack, mezzanine).
- **Lidar** published as `sensor_msgs/PointCloud2` on `/unitree_lidar/points` and displayed live in RViz.
- **Depth camera** (D455-style) streams: RGB image (`/rgb_image`), depth image and point cloud.
- **C++ controller** (`go2_controller`) driven by velocity commands (`lx` for forward speed, `az` for yaw rate).
- Dedicated RViz configuration showing the robot model, grid, camera image and point clouds side by side with Gazebo.
- Lidar-based **obstacle avoidance**, **inverse kinematics** and **SLAM + Nav2 localization** (in progress, see [Roadmap](#roadmap)).

---

## Screenshots

### Warehouse world

<table>
  <tr>
    <td width="50%"><img src="images/world-warehouse-overview.png" alt="Warehouse overview in Gazebo"><br><sub>Warehouse overview, with the Go2 in the middle of the floor</sub></td>
    <td width="50%"><img src="images/go2-in-warehouse.png" alt="Go2 walking past a pallet jack"><br><sub>Go2 walking past a pallet jack</sub></td>
  </tr>
  <tr>
    <td width="50%"><img src="images/go2-closeup-warehouse.png" alt="Close-up of the Go2 in the warehouse"><br><sub>Close-up of the Go2 model</sub></td>
    <td width="50%"><img src="images/go2-closeup-selected.png" alt="Go2 selected in Gazebo with its bounding box"><br><sub>Go2 selected in Gazebo (bounding box)</sub></td>
  </tr>
</table>

### Lidar in RViz

<table>
  <tr>
    <td width="50%"><img src="images/rviz-robot-model.png" alt="Go2 robot model in RViz"><br><sub>Robot model in RViz, point cloud displays disabled</sub></td>
    <td width="50%"><img src="images/rviz-lidar-pointcloud.png" alt="Lidar point cloud around the Go2 in RViz"><br><sub>Lidar point cloud from <code>/unitree_lidar/points</code></sub></td>
  </tr>
  <tr>
    <td width="50%"><img src="images/sim-lidar-live.png" alt="Gazebo and RViz side by side, Lidar streaming"><br><sub>Gazebo and RViz side by side, live Lidar scan</sub></td>
    <td width="50%"><img src="images/sim-lidar-scan.png" alt="Lidar scan while the robot moves through the warehouse"><br><sub>Lidar scan while the robot moves</sub></td>
  </tr>
</table>

### Early test world (primitives and camera feed)

<table>
  <tr>
    <td width="50%"><img src="images/early-test-world.png" alt="Go2 in an empty Gazebo world with a green box"><br><sub>First test world with simple primitives</sub></td>
    <td width="50%"><img src="images/early-test-camera-lidar.png" alt="RViz with Lidar rings and camera image next to Gazebo"><br><sub>RGB camera display and Lidar rings</sub></td>
  </tr>
</table>

---

## The robot

The Go2 carries a **Unitree 4D LiDAR L1** in its head and a front camera, which are the sensors the simulation reproduces.

<table>
  <tr>
    <td width="50%"><img src="images/go2-hardware-side.png" alt="Go2 side view with labelled parts"></td>
    <td width="50%"><img src="images/go2-hardware-front.png" alt="Go2 three-quarter view with labelled parts"></td>
  </tr>
</table>

<sub>Hardware diagrams: Unitree Go2 documentation. All rights belong to Unitree Robotics.</sub>

---

## Architecture

```mermaid
flowchart LR
    CTRL["go2_controller (C++)<br/>velocity commands lx / az"] --> GZ
    GZ["Gazebo Sim<br/>Go2 model + warehouse world"] -->|"/unitree_lidar/points"| RV
    GZ -->|"/rgb_image, depth"| RV
    RV["RViz<br/>robot model, point clouds, camera"]
```

---

## Getting started

> Replace the placeholders in `<...>` with the exact package, launch file and executable names of your workspace.

### Prerequisites

- Ubuntu with a ROS 2 distribution installed (`<ros2-distro>`)
- Gazebo Sim and the ROS 2 / Gazebo bridge
- `colcon` and `rosdep`

### Build

```bash
git clone <repository-url>
cd <repository>/go2_control_ws

rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install
source install/setup.bash
```

### Run

```bash
# Terminal 1 - Gazebo + RViz
ros2 launch <simulation_package> <simulation_launch_file>

# Terminal 2 - controller
ros2 run <controller_package> go2_controller
```

---

## Controlling the robot

The controller reads velocity commands and applies them to the robot:

| Command | Meaning | Example |
|---------|---------|---------|
| `lx`    | Linear speed along x (forward / backward), in m/s | `lx 0.3` |
| `az`    | Angular speed around z (yaw), in rad/s | `az -0.3` |

Send `lx 0` and `az 0` to stop the robot.

---

## Roadmap

- [x] Go2 model in Gazebo Sim, simple world and warehouse world
- [x] Lidar point cloud in RViz
- [x] Camera streams (RGB and depth)
- [x] C++ velocity controller
- [ ] Lidar-based obstacle avoidance
- [ ] Inverse kinematics for gait and leg control
- [ ] SLAM and Nav2 localization

---

## Author

**Ossama Draoui**, final-year engineering student at ENIB (Brest), focused on embedded systems, robotics and deep learning.

[LinkedIn](https://www.linkedin.com/in/ossama-draoui)
