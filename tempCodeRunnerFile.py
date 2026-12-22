("models", exist_ok=True)

df = pd.read_csv("data/ads.csv")

x = df.drop("Sales", axis=1)
y = df["Sales"]
