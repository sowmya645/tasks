import os
import json
from multiprocessing import Pool, cpu_count
from bulk import process_file
from decorator import time_it

class PerformanceService:

    def __init__(self, data_path, output_path):
        self.data_path = data_path
        self.output_path = output_path
        self.files = [
            os.path.join(self.data_path, f)
            for f in os.listdir(self.data_path)
            if f.endswith(".csv")
        ]

    @time_it
    def run_baseline(self):
        results = []
        for file in self.files:
            results.append(process_file(file))
        return results

    @time_it
    def run_optimized(self):
        with Pool(cpu_count()) as pool:
            results = pool.map(process_file, self.files)
        return results

    def generate_report(self):
        _, base_time = self.run_baseline()
        _, opt_time = self.run_optimized()

        report = {
            "filesProcessed": len(self.files),
            "baselineSeconds": round(base_time, 2),
            "optimizedSeconds": round(opt_time, 2),
            "speedupX": round(base_time / opt_time, 2),
            "methodUsed": "multiprocessing"
        }

        os.makedirs(self.output_path, exist_ok=True)

        with open(os.path.join(self.output_path, "performance_results.json"), "w") as f:
            json.dump(report, f, indent=4)