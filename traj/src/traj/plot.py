from matplotlib import pyplot as plt
import numpy as np
import sys
from pathlib import Path

joint_colors = ['r', 'b', 'g', 'c', 'm', 'y', 'k', 'w']

# Counter for each script to enumerate saved images
_plot_counters = {}

"""
Plot a 1 dimensional trajectory. Plots position, velocity, acceleration, and jerk versus time
in separate subplots.
Uses the entire provided figure, adding subplots as needed.
"""
def plot_trajectory(figure, position, velocity, acceleration, jerk, n_points=300, j_max=None,
        a_max=None, v_max=None, p_max=None):
    boundaries = jerk.boundaries
    plot_times = np.linspace(position.boundaries[0], position.boundaries[-1], n_points)
    positions = np.array([position(t) for t in plot_times])
    velocities = np.array([velocity(t) for t in plot_times])
    accelerations = np.array([acceleration(t) for t in plot_times])
    jerks = np.array([jerk(t) for t in plot_times])
    axes = figure.subplots(4, sharex=True)
    for joint_i in range(positions.shape[1]):
        c = joint_colors[joint_i]
        axes[0].plot(plot_times, positions[:,joint_i], c=c)
        axes[0].set_ylabel('position')
        axes[1].plot(plot_times, velocities[:,joint_i], c=c)
        axes[1].set_ylabel('velocity')
        axes[2].plot(plot_times, accelerations[:,joint_i], c=c)
        axes[2].set_ylabel('acceleration')
        axes[3].plot(plot_times, jerks[:,joint_i], c=c)
        axes[3].set_ylabel('jerk')

    axes[0].vlines(boundaries, positions.min(), positions.max(), color=(0.8, 0.8, 0.8))

    if p_max is not None:
        axes[0].plot(plot_times, [p_max] * len(plot_times), '--', color='red')
        axes[0].plot(plot_times, [-p_max] * len(plot_times), '--', color='red')

    if v_max is not None:
        axes[1].plot(plot_times, [v_max] * len(plot_times), '--', color='red')
        axes[1].plot(plot_times, [-v_max] * len(plot_times), '--', color='red')
        axes[1].vlines(boundaries, -v_max, v_max, color=(0.8, 0.8, 0.8))

    if a_max is not None:
        axes[2].plot(plot_times, [a_max] * len(plot_times), '--', color='red')
        axes[2].plot(plot_times, [-a_max] * len(plot_times), '--', color='red')
        axes[2].vlines(boundaries, -a_max, a_max, color=(0.8, 0.8, 0.8))

    if j_max is not None:
        axes[3].plot(plot_times, [j_max] * len(plot_times), '--', color='red')
        axes[3].plot(plot_times, [-j_max] * len(plot_times), '--', color='red')
        axes[3].vlines(boundaries, -j_max, j_max, color=(0.8, 0.8, 0.8))
    plt.legend()

"""
Plot the positions for a 2 dimensional path on the provided matplotlib axes.
"""
def plot_2d_path(axes, piecewise_function, npoints, linewidth=1.0, label='path points'):
    """
    Plot a 2d path that is represented as a piecewise function of a single variable.
    """
    S, path_points = piecewise_function.sample(npoints)
    axes.plot(path_points[:,0], path_points[:,1], 'r.-', linewidth=linewidth, label=label)
    axes.set_title('Joint space path')
    axes.set_xlabel('Joint 1')
    axes.set_ylabel('Joint 2')


def get_plot_counter(script_name):
    """Get and increment the plot counter for a given script"""
    if script_name not in _plot_counters:
        _plot_counters[script_name] = 0
    _plot_counters[script_name] += 1
    return _plot_counters[script_name]


def save_plot(fig=None, script_name=None, dpi=150):
    """
    Save the current plot to results folder instead of showing it.
    
    Args:
        fig: matplotlib figure object (if None, uses plt.gcf())
        script_name: name of the script (if None, uses __file__)
        dpi: resolution for saved image
    """
    if fig is None:
        fig = plt.gcf()
    
    if script_name is None:
        # Get the calling script's name
        frame = sys._getframe(1)
        script_path = frame.f_globals.get('__file__', 'unknown')
        script_name = Path(script_path).stem
    
    # Create results directory in parent of examples
    # Find the project root (parent of traj directory)
    traj_dir = Path(__file__).parent
    project_root = traj_dir.parent
    results_dir = project_root / 'results'
    results_dir.mkdir(exist_ok=True)
    
    # Get counter and create filename
    counter = get_plot_counter(script_name)
    filename = f"{script_name}_{counter:02d}.png"
    filepath = results_dir / filename
    
    # Save the plot
    fig.savefig(filepath, dpi=dpi, bbox_inches='tight')
    print(f"Saved plot to: {filepath}")
    
    # Close the figure to free memory
    plt.close(fig)


def plot_synchronized_trajectory(traj_time, traj_pos, traj_vel, traj_acc, traj_jrk,
                                  waypt_times=None, waypt_positions=None, waypt_velocities=None,
                                  figsize=(12, 10)):
    """
    Plot synchronized multi-DOF trajectory with position, velocity, acceleration, and jerk.
    Designed for notebook inline plotting.

    Args:
        traj_time: List/array of time values
        traj_pos: List of position arrays for each joint
        traj_vel: List of velocity arrays for each joint
        traj_acc: List of acceleration arrays for each joint
        traj_jrk: List of jerk arrays for each joint
        waypt_times: Optional list of waypoint times to mark
        waypt_positions: Optional list of waypoint positions (n_waypoints x n_joints)
        waypt_velocities: Optional list of waypoint velocities (n_waypoints x n_joints)
        figsize: Figure size tuple
    """
    n_joints = len(traj_pos)
    fig, axes = plt.subplots(4, 1, sharex=True, figsize=figsize)

    for jt in range(n_joints):
        c = joint_colors[jt % len(joint_colors)]
        axes[0].plot(traj_time, traj_pos[jt], c=c, label=f'Joint {jt+1}')
        axes[1].plot(traj_time, traj_vel[jt], c=c, label=f'Joint {jt+1}')
        axes[2].plot(traj_time, traj_acc[jt], c=c, label=f'Joint {jt+1}')
        axes[3].plot(traj_time, traj_jrk[jt], c=c, label=f'Joint {jt+1}')

        # Plot waypoints if provided
        if waypt_times is not None and waypt_positions is not None:
            waypt_pos_jt = [waypt_positions[wpt][jt] for wpt in range(len(waypt_positions))]
            axes[0].plot(waypt_times, waypt_pos_jt, '*', c=c, markersize=10)
        if waypt_times is not None and waypt_velocities is not None:
            waypt_vel_jt = [waypt_velocities[wpt][jt] for wpt in range(len(waypt_velocities))]
            axes[1].plot(waypt_times, waypt_vel_jt, '*', c=c, markersize=10)

    axes[0].grid(True)
    axes[1].grid(True)
    axes[2].grid(True)
    axes[3].grid(True)
    axes[0].set_ylabel('Position')
    axes[1].set_ylabel('Velocity')
    axes[2].set_ylabel('Acceleration')
    axes[3].set_ylabel('Jerk')
    axes[3].set_xlabel('Time')
    axes[0].legend(loc='best', ncol=min(n_joints, 4))
    plt.tight_layout()
    return fig


def plot_trajectory_inline(position, velocity, acceleration, jerk, n_points=300,
                           j_max=None, a_max=None, v_max=None, p_max=None, figsize=(12, 10)):
    """
    Plot trajectory inline in notebook. Wrapper around plot_trajectory that returns figure.

    Args:
        position: PiecewiseFunction for position
        velocity: PiecewiseFunction for velocity
        acceleration: PiecewiseFunction for acceleration
        jerk: PiecewiseFunction for jerk
        n_points: Number of points to sample
        j_max, a_max, v_max, p_max: Optional limits to plot
        figsize: Figure size tuple
    """
    fig = plt.figure(figsize=figsize)
    plot_trajectory(fig, position, velocity, acceleration, jerk, n_points,
                   j_max, a_max, v_max, p_max)
    plt.tight_layout()
    return fig


def plot_2d_path_inline(piecewise_function, path_waypoints=None, npoints=100,
                        linewidth=1.0, label='path points', figsize=(8, 8)):
    """
    Plot 2D path inline in notebook.

    Args:
        piecewise_function: PiecewiseFunction representing the path
        path_waypoints: Optional original waypoints to plot
        npoints: Number of points to sample
        linewidth: Line width
        label: Label for the path
        figsize: Figure size tuple
    """
    fig, ax = plt.subplots(figsize=figsize)
    plot_2d_path(ax, piecewise_function, npoints, linewidth, label)
    if path_waypoints is not None:
        ax.plot([q[0] for q in path_waypoints], [q[1] for q in path_waypoints],
               'bx', label='original waypoints', markersize=10)
    ax.legend()
    ax.grid(True)
    plt.tight_layout()
    return fig

