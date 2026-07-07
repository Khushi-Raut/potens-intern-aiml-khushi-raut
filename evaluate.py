import os
import csv
import json

from baseline import BaselineClassifier
from agent import process_ticket


# Initialize baseline model
baseline = BaselineClassifier()


examples_folder = "examples"
results_folder = "outputs"
example_outputs_folder = "examples/outputs"


# Create output directories
os.makedirs(results_folder, exist_ok=True)
os.makedirs(example_outputs_folder, exist_ok=True)


results = []


# Process all example inputs
for filename in sorted(os.listdir(examples_folder)):

    # Skip output folder
    if filename == "outputs":
        continue

    if not filename.endswith(".txt"):
        continue


    file_path = os.path.join(
        examples_folder,
        filename
    )


    with open(file_path, "r") as file:
        ticket = file.read().strip()


    print(f"Processing {filename}...")


    # Run baseline
    baseline_result = baseline.predict(ticket)


    # Run agent
    agent_result = process_ticket(ticket)


    # Save individual agent output
    output_filename = filename.replace(
        ".txt",
        ".json"
    )


    with open(
        os.path.join(
            example_outputs_folder,
            output_filename
        ),
        "w"
    ) as output_file:

        json.dump(
            {
                "input": ticket,
                "agent_output": agent_result
            },
            output_file,
            indent=4
        )


    # Store comparison result
    results.append(
        {
            "Example": filename,

            "Ticket": ticket,

            "Baseline Category":
                baseline_result["category"],

            "Baseline Confidence":
                baseline_result["confidence"],

            "Agent Category":
                agent_result["category"],

            "Agent Priority":
                agent_result["priority"],

            "Agent Confidence":
                agent_result["confidence"],

            "Next Tool":
                agent_result["next_tool"],

            "Escalated":
                "Yes"
                if agent_result["next_tool"] == "escalate_to_human"
                else "No"
        }
    )


# Save comparison CSV

csv_path = os.path.join(
    results_folder,
    "results.csv"
)


with open(
    csv_path,
    "w",
    newline=""
) as csv_file:


    writer = csv.DictWriter(
        csv_file,
        fieldnames=results[0].keys()
    )

    writer.writeheader()

    writer.writerows(results)



print("\nEvaluation completed successfully.")
print(f"Comparison report: {csv_path}")
print(f"Agent outputs saved in: {example_outputs_folder}")