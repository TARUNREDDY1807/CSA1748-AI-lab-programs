import random

def vacuum_agent(location, status):
    print(f"At{location}, Status: {status}")
    if status[location] == 'Dirty':
        return 'Suck'
    elif location == 'A':
        return 'Right'
    elif location == 'B':
        return 'Left'
    
    env_status = {'A': random.choice(['clean', 'Dirty']), 
                  'B': random.choice(['clean', 'Dirty'])}
    agent_loc = random.choice(['A','B'])

    for _ in range(4):
        action = vacuum_agent(agent_loc, env_status)
    print(f"Action: {action}")
    if action == 'Suck':
        env_status[agent_loc] = 'Clean'
    elif action == 'Right':
        agent_loc = 'B'
    elif action == 'Left':
        agent_loc = 'A'
    print("-" * 20)