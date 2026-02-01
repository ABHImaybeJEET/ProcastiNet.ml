import numpy as np
import pandas as pd
import uuid

np.random.seed(42)

USER_STYLES = {
    "early": {"base_ratio": 0.7},
    "normal": {"base_ratio": 0.4},
    "last_minute": {"base_ratio": 0.15},
}

def generate_single_task():
    deadline_hours = np.random.randint(6, 120)
    difficulty = np.random.randint(1, 6)
    user_style = np.random.choice(list(USER_STYLES.keys()))

    urgency_slope = np.random.uniform(0.8, 1.5)
    noise_level = np.random.uniform(0.05, 0.2)

    base_ratio = USER_STYLES[user_style]["base_ratio"]
    difficulty_penalty = difficulty * 0.05
    noise = np.random.normal(0, noise_level)

    start_ratio = base_ratio - difficulty_penalty + noise
    start_ratio = max(0.02, min(start_ratio, 0.95))

    start_time = round(deadline_hours * start_ratio, 2)
    started = 1 if start_time > 0 else 0

    return {
        "task_id": str(uuid.uuid4()),
        "deadline_hours": deadline_hours,
        "difficulty": difficulty,
        "user_style": user_style,
        "urgency_slope": urgency_slope,
        "noise_level": noise_level,
        "start_time": start_time,
        "started": started
    }

def generate_dataset(n_samples=5000):
    data = [generate_single_task() for _ in range(n_samples)]
    return pd.DataFrame(data)

if __name__ == "__main__":
    df = generate_dataset(5000)
    df.to_csv("synthetic_tasks.csv", index=False)
    print("Generated dataset:", df.shape)
