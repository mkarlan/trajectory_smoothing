#!/usr/bin/env python
"""
Simple example that parametrizes a 2d joint-space path.
"""
# import sys
# from pathlib import Path
# # Add parent directory to path to import traj
# sys.path.insert(0, str(Path(__file__).parent.parent))

from matplotlib import pyplot as plt
import numpy as np
import trajectory_smoothing as traj
import os
from trajectory_smoothing.plot import save_plot

## limits 
max_positions     = [  30.0,    30.0]
max_velocities    = [   3.0,     3.0]
max_accelerations = [   4.0,     4.0]
max_jerks         = [  10.0,    10.0]

# Get plot parameter from environment variable, default to True
plot_trajectory = os.getenv('PLOT_TRAJECTORY', 'True').lower() == 'true'

# path
path = np.array([(0.0, 0.0), (0.2, 0.4), (0.8, 0.6), (1.0, 1.0) ])
path = np.array([(0.0, 0.0), (0.3, 0.6), (0.9, 0.9) ])
v_start= [ 0.0, 0.0]
v_end  = [ 0.0, 0.0]

(trajectory_position_function, trajectory_velocity_function, trajectory_acceleration_function,
 trajectory_jerk_function) = traj.trajectory_for_path_v2(path,  v_start, v_end, max_velocities, max_accelerations, max_jerks)

if plot_trajectory:
    traj.plot.plot_trajectory(plt.figure(), trajectory_position_function, trajectory_velocity_function,
                          trajectory_acceleration_function, trajectory_jerk_function)
    save_plot(plt.gcf(), 'example_toppra_s_variable')
    plt.figure()
    traj.plot.plot_2d_path(plt.gca(), trajectory_position_function, 100, label='trajectory points')
    # Plot the waypoints in the original path for comparison.
    plt.plot([q[0] for q in path], [q[1] for q in path], 'bx', label='original waypoints')
    save_plot(plt.gcf(), 'example_toppra_s_variable')
