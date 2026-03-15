# Bulk Performance Processor

python main.py 

## Why Multiprocessing?

Multiprocessing was chosen because CSV parsing and data cleaning are CPU-intensive tasks.
Python threading is limited by the Global Interpreter Lock (GIL), whereas multiprocessing
allows true parallel execution across CPU cores, leading to faster batch processing.

https://github.com/sowmya645/tasks.git