import pandas as pd
import numpy as np
import json
import os

from utils.file_utils import read_csv_file, ensure_output_folder


class ReportService:
    def __init__(self, input_path, output_path):
        self.input_path = input_path
        self.output_path = output_path

    # -----------------------------
    # Load Data
    # -----------------------------
    def load_data(self):
        try:
            students = read_csv_file(self.input_path, "students.csv")
            attendance = read_csv_file(self.input_path, "attendance.csv")
            marks = read_csv_file(self.input_path, "marks.csv")
            return students, attendance, marks
        except FileNotFoundError as e:
            print(f"❌ Error: {e}")
            exit(1)

    # -----------------------------
    # Clean Data
    # -----------------------------
    def clean_data(self, df):
        df = df.drop_duplicates()
        df = df.replace("", np.nan)
        df = df.fillna(0)
        return df

    # -----------------------------
    # Generate Per Student Report
    # -----------------------------
    def generate_report(self):
        students, attendance, marks = self.load_data()

        students = self.clean_data(students)
        attendance = self.clean_data(attendance)
        marks = self.clean_data(marks)

        # Convert numeric columns properly
        attendance["totalClasses"] = pd.to_numeric(attendance["totalClasses"], errors="coerce").fillna(0)
        attendance["attendedClasses"] = pd.to_numeric(attendance["attendedClasses"], errors="coerce").fillna(0)
        marks["marks"] = pd.to_numeric(marks["marks"], errors="coerce").fillna(0)

        # Attendance Percentage
        attendance["attendancePercent"] = (
            attendance["attendedClasses"] / attendance["totalClasses"]
        ) * 100

        # Average Marks per student
        avg_marks = (
            marks.groupby("studentId")["marks"]
            .mean()
            .reset_index()
            .rename(columns={"marks": "avgMarks"})
        )

        # Merge all data
        report = students.merge(
            attendance[["studentId", "attendancePercent"]],
            on="studentId",
            how="left"
        )

        report = report.merge(
            avg_marks,
            on="studentId",
            how="left"
        )

        # Fill missing numeric values
        report["attendancePercent"] = report["attendancePercent"].fillna(0)
        report["avgMarks"] = report["avgMarks"].fillna(0)

        # PASS / FAIL logic
        report["status"] = np.where(report["avgMarks"] >= 50, "PASS", "FAIL")

        return report

    # -----------------------------
    # Generate Output Files
    # -----------------------------
    def generate_outputs(self):
        report = self.generate_report()

        ensure_output_folder(self.output_path)

        # Save report.csv
        report_path = os.path.join(self.output_path, "report.csv")
        report.to_csv(report_path, index=False)

        # Create summary.json
        summary = {
            "totalStudents": int(len(report)),
            "avgAttendance": float(report["attendancePercent"].mean()),
            "avgMarks": float(report["avgMarks"].mean()),
            "passCount": int((report["status"] == "PASS").sum()),
            "failCount": int((report["status"] == "FAIL").sum()),
            "top3Students": report.sort_values(
                by="avgMarks", ascending=False
            ).head(3)["name"].tolist()
        }

        summary_path = os.path.join(self.output_path, "summary.json")

        with open(summary_path, "w") as f:
            json.dump(summary, f, indent=4)

        print("✅ Batch Report Generated Successfully!")
        print(f"📄 Report: {report_path}")
        print(f"📊 Summary: {summary_path}")