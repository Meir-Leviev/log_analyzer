import csv

def load_csv(path) -> list:
    logs = []
    with open(path, 'r') as f:
        logs = [log for log in csv.reader(f)]
    return logs

def get_external_ip(logs) -> list:
    external_ip = [log[1] for log in logs if not log[1].startswith("192.168") and not log[1].startswith("10.")]
    return external_ip