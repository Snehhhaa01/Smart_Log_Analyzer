# Enterprise Smart Log Analyzer

A production-style Python command-line tool designed to analyze and monitor server log files.

## Features

- Log level detection (INFO, WARNING, ERROR)
- Date range filtering
- Most frequent error identification
- Critical alert system
- CSV report export
- Modular and scalable architecture

## Technologies Used

- Python
- OOP
- Regular Expressions
- Argparse
- CSV module

## Usage

Basic usage:
python main.py sample.log

With date filtering:
python main.py sample.log --start 2026-02-14 --end 2026-02-15

## Output

- Console summary report
- CSV export file (report.csv)

## Future Enhancements

- Multi-threaded processing for large log files
- REST API integration
- Real-time log streaming
- Cloud deployment support
