import csv

def load_csv(path) -> list:
    logs = []
    with open(path, 'r') as f:
        logs = [log for log in csv.reader(f)]
    return logs

def get_external_ip(logs) -> list:
    external_ip = [log[1] for log in logs if not log[1].startswith("192.168") and not log[1].startswith("10.")]
    return external_ip

def get_sensitive_port(logs) -> list:
    sensitive_ports = [log for log in logs if log[3] in ["22", "23", "3389"]]
    return sensitive_ports

def get_large_packets(logs) -> list:
    large_packets = [log for log in logs if int(log[-1]) > 5000]
    return large_packets

def tag_traffic_data(logs : list[list]):
    tagged_logs = [(log + ["LARGE"]) if int(log[-1]) > 5000 else (log + ["NORMAL"]) for log in logs ]
    return tagged_logs