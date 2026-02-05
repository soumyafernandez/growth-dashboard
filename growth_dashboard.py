import csv

stages = []
users = []

with open("users.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        stages.append(row["stage"])
        users.append(int(row["users"]))

print("=== GROWTH DASHBOARD ===")

# Total conversion
conversion_rate = (users[-1] / users[0]) * 100

print("Overall Conversion Rate:", round(conversion_rate, 2), "%")

# Find biggest drop
max_drop = 0
drop_stage = ""

for i in range(len(users) - 1):
    drop = users[i] - users[i+1]
    if drop > max_drop:
        max_drop = drop
        drop_stage = stages[i] + " → " + stages[i+1]

print("Biggest Drop Stage:", drop_stage)

# Auto insight
if conversion_rate < 20:
    print("Insight: Low conversion rate. Improve onboarding and payment flow.")
else:
    print("Insight: Funnel performance is healthy.")

print("\nFunnel Details:")
for i in range(len(stages)):
    print(stages[i], ":", users[i])
