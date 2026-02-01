import pandas as pd
import matplotlib.pyplot as plt
from lifelines import CoxPHFitter

def load_data(path="synthetic_tasks.csv"):
    df = pd.read_csv(path)
    df = pd.get_dummies(df, columns=["user_style"], drop_first=True)
    return df

def train_survival_model(df):
    features = [
        "deadline_hours",
        "difficulty",
        "urgency_slope",
        "noise_level",
        "user_style_normal",
        "user_style_last_minute"
    ]

    cph = CoxPHFitter()
    cph.fit(
        df[features + ["start_time", "started"]],
        duration_col="start_time",
        event_col="started"
    )

    return cph, features

if __name__ == "__main__":
    df = load_data()
    model, features = train_survival_model(df)

    model.print_summary()

    # ---- SURVIVAL CURVE (THIS IS THE ONLY CURVE YOU NEED) ----
    sample = df[features].iloc[[0]]
    survival_fn = model.predict_survival_function(sample)

    survival_fn.plot()
    plt.title("Survival Curve: Probability Task Not Started Yet")
    plt.xlabel("Time (hours before deadline)")
    plt.ylabel("Survival Probability")
    plt.show()
