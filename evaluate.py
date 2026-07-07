import os
import csv

from baseline import BaselineClassifier
from agent import process_ticket

# Initialize baseline classifier
baseline = BaselineClassifier()

examples_folder = "examples"
output_folder = "outputs"

os.makedirs(output_folder, exist_ok=True)

results = []

# Process every example
for file in sorted(os.listdir(examples_folder)):

    if not file.endswith(".txt"):
        continue

    with open(os.path.join(examples_folder, file), "r") as f:
        ticket = f.read().strip()

    baseline_result = baseline.predict(ticket)
    agent_result = process_ticket(ticket)

    results.append({
        "Example": file,
        "Ticket": ticket,
        "Baseline Category": baseline_result["category"],
        "Baseline Confidence": baseline_result["confidence"],
        "Agent Category": agent_result["category"],
        "Agent Priority": agent_result["priority"],
        "Agent Confidence": agent_result["confidence"],
        "Next Tool": agent_result["next_tool"]
    })

# Save CSV
csv_path = os.path.join(output_folder, "results.csv")

with open(csv_path, "w", newline="") as csvfile:

    writer = csv.DictWriter(csvfile, fieldnames=results[0].keys())

    writer.writeheader()

    writer.writerows(results)

print(f"Evaluation completed.")
print(f"Results saved to {csv_path}")