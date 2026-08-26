import pandas as pd

total_count = 0
info_count = 0
warning_count = 0
error_count = 0

errors = []
warnings = []

with open('application.log', 'r') as file:
    for line in file:
        line = line.strip()
        total_count += 1
        if line.startswith('INFO'):
            info_count += 1
        elif line.startswith('WARNING'):
            warning_count += 1
            warnings.append(line)
        elif line.startswith('ERROR'):
            error_count += 1
            errors.append(line)

with open('error_log.txt', 'w') as error_file:
    for error in errors:
        error_file.write(error + '\n')

with open('warning_log.txt', 'w') as warning_file:
    for warning in warnings:
        warning_file.write(warning + '\n')

print("=== LOG ANALYSIS METRICS ===")
print(f"Total log entries:   {total_count}")
print(f"INFO occurrences:    {info_count}")
print(f"WARNING occurrences: {warning_count}")
print(f"ERROR occurrences:   {error_count}")
print()
print("Saved filtered entries to 'error_log.txt' and 'warning_log.txt'.")
print()

with open('application.log', 'r') as file:
    rows = [line.strip().split(' - ', 1) for line in file]

df = pd.DataFrame(rows, columns=["LogLevel", "Message"])
level_counts = df["LogLevel"].value_counts()
print("=== PANDAS FREQUENCY ANALYSIS ===")
print("Log Level Frequency:")
print(level_counts.to_string())
print()

# Percentage Distribution
level_percentages = df["LogLevel"].value_counts(normalize=True) * 100
print("Log Level Percentage Distribution:")
print(level_percentages.map("{:.2f}%".format).to_string())
