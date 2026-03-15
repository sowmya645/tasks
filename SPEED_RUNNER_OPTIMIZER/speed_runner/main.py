import argparse
from service import PerformanceService

def main():
    input_path = "bulk_data"
    output_path = "output"
    service = PerformanceService(input_path, output_path)
    service.generate_report()

    print("Performance report generated!")

if __name__ == "__main__":
    main()