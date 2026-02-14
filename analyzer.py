from collections import defaultdict
from utils import extract_log_level, extract_timestamp
import csv


class LogAnalyzer:
    def __init__(self, file_path):
        self.file_path = file_path
        self.total_logs = 0
        self.level_count = defaultdict(int)
        self.error_messages = defaultdict(int)

    def analyze_logs(self, start_date=None, end_date=None):
        try:
            with open(self.file_path, "r") as file:
                for line in file:
                    timestamp = extract_timestamp(line)

                    if start_date and end_date and timestamp:
                        if not (start_date <= timestamp <= end_date):
                            continue

                    self.total_logs += 1
                    level = extract_log_level(line)

                    if level:
                        self.level_count[level] += 1

                        if level == "ERROR":
                            message = line.split("ERROR")[-1].strip()
                            self.error_messages[message] += 1

        except FileNotFoundError:
            print("Error: Log file not found.")

    def generate_summary(self):
        return {
            "Total Logs": self.total_logs,
            "INFO": self.level_count["INFO"],
            "WARNING": self.level_count["WARNING"],
            "ERROR": self.level_count["ERROR"],
        }

    def get_most_frequent_error(self):
        if not self.error_messages:
            return None
        return max(self.error_messages, key=self.error_messages.get)

    def detect_critical_alert(self, threshold=5):
        if self.level_count["ERROR"] > threshold:
            return "CRITICAL ALERT: High number of errors detected!"
        return "System operating within normal limits."

    def export_to_csv(self, filename="report.csv"):
        summary = self.generate_summary()

        with open(filename, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Metric", "Count"])
            for key, value in summary.items():
                writer.writerow([key, value])
