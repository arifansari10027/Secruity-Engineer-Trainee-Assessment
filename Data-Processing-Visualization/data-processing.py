
import requests
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Fetch data from API
API_URL = "https://6b113bc41d9340df4e969e31.mockapi.io/scoreapi/Students"

response = requests.get(API_URL, timeout=15)
response.raise_for_status()

data = response.json()

# Convert JSON into DataFrame
df = pd.DataFrame(data)

# Calculate average score
average_score = df["Score"].mean()

print(df)
print(f"Average Score: {average_score:.2f}")

# Create bar chart
plt.figure(figsize=(12, 6))

plt.bar(df["Name"], df["Score"])

plt.axhline(
    y=average_score,
    color="red",
    linestyle="--",
    label=f"Average: {average_score:.2f}"
)

plt.xlabel("Students")
plt.ylabel("Scores")
plt.title("Student Test Score Analysis")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.show()