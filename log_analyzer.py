import pandas as pd

# ---------------------------------------------------------
# Step 1: Create application.log with at least 30 log entries
# ---------------------------------------------------------
log_entries = [
    "INFO - Application started",
    "INFO - Configuration loaded",
    "INFO - Initializing database connection pool",
    "INFO - Database connected",
    "INFO - Cache initialized",
    "INFO - User login successful - UserID: 101",
    "WARNING - High memory usage detected: 78%",
    "INFO - Task scheduled: cleanup_temp_files",
    "ERROR - Database connection failed: timeout after 5000ms",
    "INFO - Retry attempt 1/3",
    "INFO - Retry successful",
    "WARNING - CPU usage spike: 88%",
    "INFO - User logout - UserID: 101",
    "INFO - User login successful - UserID: 102",
    "ERROR - Payment service unavailable",
    "WARNING - Disk space low on /var/log: 12% remaining",
    "INFO - Retry attempt 1/3 for Payment service",
    "ERROR - Payment service request timed out",
    "INFO - User login successful - UserID: 103",
    "WARNING - API rate limit reaching threshold: 85% quota used",
    "INFO - Background job executed: send_digest_emails",
    "ERROR - Failed to load user profile: Record not found",
    "INFO - Cache invalidated for key: user_104",
    "WARNING - Deprecated API call received from Client v1.2",
    "INFO - User login successful - UserID: 104",
    "ERROR - Storage write error: Permission denied",
    "INFO - File upload successful - size: 4.2MB",
    "WARNING - Memory usage high: 82%",
    "ERROR - Third-party webhook delivery failed: HTTP 500",
    "INFO - System health check passed",
    "INFO - Application shutting down gracefully",
]

# Write entries to application.log
with open("application.log", "w") as f:
    for entry in log_entries:
        f.write(entry + "\n")

print("Created application.log with", len(log_entries), "entries.\n")

# ---------------------------------------------------------
# Step 2: Read application.log and count levels
# ---------------------------------------------------------
total_count = 0
info_count = 0
warning_count = 0
error_count = 0

errors = []
warnings = []

with open("application.log", "r") as f:
    for line in f:
        total_count += 1
        line_clean = line.strip()

        if line_clean.startswith("INFO"):
            info_count += 1
        elif line_clean.startswith("WARNING"):
            warning_count += 1
            warnings.append(line_clean)
        elif line_clean.startswith("ERROR"):
            error_count += 1
            errors.append(line_clean)

# Print metrics
print("=== LOG ANALYSIS METRICS ===")
print(f"Total log entries:   {total_count}")
print(f"INFO occurrences:    {info_count}")
print(f"WARNING occurrences: {warning_count}")
print(f"ERROR occurrences:   {error_count}\n")

# ---------------------------------------------------------
# Step 3: Write errors.txt and warnings.txt
# ---------------------------------------------------------
with open("errors.txt", "w") as f:
    for err in errors:
        f.write(err + "\n")

with open("warnings.txt", "w") as f:
    for warn in warnings:
        f.write(warn + "\n")

print("Saved filtered entries to 'errors.txt' and 'warnings.txt'.\n")

# ---------------------------------------------------------
# Bonus Step: Pandas Frequency Analysis
# ---------------------------------------------------------
print("=== PANDAS FREQUENCY ANALYSIS ===")

# Read the log file into a DataFrame splitting by ' - ' separator
df = pd.read_csv(
    "application.log", sep=" - ", engine="python", names=["LogLevel", "Message"]
)

# Level Frequencies
level_counts = df["LogLevel"].value_counts()
print("Log Level Frequency:")
print(level_counts.to_string())
print()

# Percentage Distribution
level_percentages = df["LogLevel"].value_counts(normalize=True) * 100
print("Log Level Percentage Distribution:")
print(level_percentages.map("{:.2f}%".format).to_string())