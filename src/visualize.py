import pandas as pd
import matplotlib.pyplot as plt

def visualize_data():
    df = pd.read_csv("../data/flights.csv")

    # Select only needed columns
    df = df[[
        'DayOfWeek', 'DepTime', 'ArrTime',
        'ArrDelay', 'Distance'
    ]].dropna()

    # 🔹 1. Histogram of Arrival Delay
    plt.figure()
    plt.hist(df['ArrDelay'], bins=50)
    plt.title("Distribution of Arrival Delay")
    plt.xlabel("Delay (minutes)")
    plt.ylabel("Frequency")
    plt.show()

    # 🔹 2. Scatter: Distance vs Delay
    plt.figure()
    plt.scatter(df['Distance'], df['ArrDelay'])
    plt.title("Distance vs Arrival Delay")
    plt.xlabel("Distance")
    plt.ylabel("Delay")
    plt.show()

    # 🔹 3. Average Delay by Day
    avg_delay = df.groupby('DayOfWeek')['ArrDelay'].mean()

    plt.figure()
    avg_delay.plot(kind='bar')
    plt.title("Average Delay by Day of Week")
    plt.xlabel("Day")
    plt.ylabel("Avg Delay")
    plt.show()

if __name__ == "__main__":
    visualize_data()