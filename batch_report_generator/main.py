import argparse
from services.report_service import ReportService


def main():
    parser = argparse.ArgumentParser(
        description="Batch Report Generator"
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Path to input folder containing CSV files"
    )

    parser.add_argument(
        "--output",
        required=True,
        help="Path to output folder"
    )

    args = parser.parse_args()

    service = ReportService(args.input, args.output)
    service.generate_outputs()


if __name__ == "__main__":
    main()