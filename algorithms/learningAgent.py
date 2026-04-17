import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

global epsilon

def plot_maze_with_path(path):
    cmap = ListedColormap(['#eef8ea', '#a8c79c'])

    plt.figure(figsize=(8, 8))
    plt.imshow(maze, cmap=cmap)

    plt.scatter(start[1], start[0], marker='o', color='#81c784', edgecolors='black',
                s=200, label='Start (Robot)', zorder=5)
    plt.scatter(goal[1], goal[0], marker='*', color='#388e3c', edgecolors='black',
                s=300, label='Goal (Diamond)', zorder=5)

    rows, cols = zip(*path)
    plt.plot(cols, rows, color='#60b37a', linewidth=4,
             label='Learned Path', zorder=4)

    plt.title('Reinforcement Learning: Robot Maze Navigation')
    plt.gca().invert_yaxis()
    plt.xticks(range(maze.shape[1]))
    plt.yticks(range(maze.shape[0]))
    plt.grid(True, alpha=0.2)
    plt.legend()
    plt.tight_layout()
    plt.show()

maze = np.array([
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [0, 0, 0, 0, 1, 0, 0, 0, 0, 1],
    [1, 1, 1, 0, 1, 0, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 1, 0, 0, 1],
    [1, 0, 1, 1, 1, 1, 1, 0, 1, 1],
    [1, 0, 1, 0, 0, 0, 0, 0, 1, 1],
    [1, 0, 1, 0, 1, 1, 1, 0, 1, 1],
    [1, 0, 1, 0, 1, 0, 0, 0, 1, 1],
    [1, 0, 1, 0, 1, 0, 1, 0, 1, 1],
    [1, 1, 1, 0, 1, 1, 1, 1, 0, 0],
    [1, 1, 1, 0, 0, 0, 0, 0, 0, 0],
])

start = (0, 0)
goal = (9, 9)

num_episodes = 5000
alpha = 0.1
gamma = 0.9
epsilon = 0.5

reward_fire = -10
reward_goal = 50
reward_step = -1

actions = [(0, -1), (0, 1), (-1, 0), (1, 0)]

Q = np.zeros(maze.shape + (len(actions),))

def is_valid(pos):
    r, c = pos
    if r < 0 or r >= maze.shape[0]:
        return False
    if c < 0 or c >= maze.shape[1]:
        return False
    if maze[r, c] == 1:
        return False
    return True


def choose_action(state):
    if np.random.random() < epsilon:
        return np.random.randint(len(actions))
    else:
        return np.argmax(Q[state])


def setup_live_plot():
    plt.ion()
    fig, ax = plt.subplots(figsize=(8, 8))
    cmap = ListedColormap(['#eef8ea', '#a8c79c'])
    ax.imshow(maze, cmap=cmap)
    ax.scatter(start[1], start[0], marker='o', color='#81c784', edgecolors='black', s=200, label='Start (Robot)', zorder=5)
    ax.scatter(goal[1], goal[0], marker='*', color='#388e3c', edgecolors='black', s=300, label='Goal (Diamond)', zorder=5)
    ax.set_title('Reinforcement Learning: Robot Maze Navigation (live)')
    ax.invert_yaxis()
    ax.set_xticks(range(maze.shape[1]))
    ax.set_yticks(range(maze.shape[0]))
    ax.grid(True, alpha=0.2)
    ax.legend(loc='upper left')
    return fig, ax


rewards_all_episodes = []

# Enable live display while training
display_live = True
live_interval = 50  # update every N episodes
if display_live:
    fig, ax = setup_live_plot()
    agent_marker = ax.scatter([], [], marker='o', color='red', edgecolors='black', s=120, zorder=6)

for episode in range(num_episodes):
    state = start
    total_rewards = 0
    done = False

    if display_live and episode % live_interval == 0:
        agent_marker.set_offsets([[state[1], state[0]]])
        fig.canvas.draw_idle()
        plt.pause(0.001)

    while not done:
        action_index = choose_action(state)
        action = actions[action_index]

        next_state = (state[0] + action[0], state[1] + action[1])

        if not is_valid(next_state):
            reward = reward_fire
            done = True
        elif next_state == goal:
            reward = reward_goal
            done = True
        else:
            reward = reward_step

        old_value = Q[state][action_index]
        next_max = np.max(Q[next_state]) if is_valid(next_state) else 0

        Q[state][action_index] = old_value + alpha * \
            (reward + gamma * next_max - old_value)

        state = next_state
        total_rewards += reward

        if display_live and episode % live_interval == 0:
            agent_marker.set_offsets([[state[1], state[0]]])
            fig.canvas.draw_idle()
            plt.pause(0.001)

    epsilon = max(0.01, epsilon * 0.995)
    rewards_all_episodes.append(total_rewards)

if display_live:
    plt.ioff()


def get_optimal_path(Q, start, goal, actions, maze, max_steps=200):
    path = [start]
    state = start
    visited = set()

    for _ in range(max_steps):
        if state == goal:
            break
        visited.add(state)

        best_action = None
        best_value = -float('inf')

        for idx, move in enumerate(actions):
            next_state = (state[0] + move[0], state[1] + move[1])

            if (0 <= next_state[0] < maze.shape[0] and
                0 <= next_state[1] < maze.shape[1] and
                maze[next_state] == 0 and
                    next_state not in visited):

                if Q[state][idx] > best_value:
                    best_value = Q[state][idx]
                    best_action = idx

        if best_action is None:
            break

        move = actions[best_action]
        state = (state[0] + move[0], state[1] + move[1])
        path.append(state)

    return path


optimal_path = get_optimal_path(Q, start, goal, actions, maze)



plot_maze_with_path(optimal_path)