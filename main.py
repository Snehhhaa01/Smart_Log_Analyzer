import argparse
from datetime import datetime
from analyzer import LogAnalyzer


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Enterprise Smart Log Analyzer - Monitor and analyze server logs"
    )
    parser.add_argument("file", help="Path to the log file")
    parser.add_argument("--start", help="Start date filter (YYYY-MM-DD)")
    parser.add_argument("--end", help="End date filter (YYYY-MM-DD)")
    return parser.parse_args()


def main():
    args = parse_arguments()

    analyzer = LogAnalyzer(args.file)

    start_date = datetime.strptime(args.start, "%Y-%m-%d") if args.start else None
    end_date = datetime.strptime(args.end, "%Y-%m-%d") if args.end else None

    analyzer.analyze_logs(start_date, end_date)

    summary = analyzer.generate_summary()

    print("\n========= LOG SUMMARY =========")
    for key, value in summary.items():
        print(f"{key}: {value}")

    most_common_error = analyzer.get_most_frequent_error()
    if most_common_error:
        print(f"Most Frequent Error: {most_common_error}")

    print(analyzer.detect_critical_alert())

    analyzer.export_to_csv()
    print("Report successfully exported to report.csv")


if __name__ == "__main__":
    main()
