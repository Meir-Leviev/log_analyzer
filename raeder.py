import csv

def load_csv(path) -> list:
    logs = []
    with open(path, 'r') as f:
        logs = [log for log in csv.reader(f)]
    return logs





