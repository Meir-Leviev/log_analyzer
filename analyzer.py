
def get_large_packets(logs) -> list:
    large_packets = [log for log in logs if int(log[-1]) > 5000]
    return large_packets

def tag_traffic_data(logs : list[list]):
    tagged_logs = [(log + ["LARGE"]) if int(log[-1]) > 5000 else (log + ["NORMAL"]) for log in logs ]
    return tagged_logs

def cnt_requests(logs):
    requests = {}
    for log in logs:
        s_ip = log[1]
        if s_ip in requests:
            requests[s_ip] += 1
        else:
            requests[s_ip] = 1
    return requests

def get_ports(logs):
    ports = {log[3] : log[4] for log in logs}
    return ports

def night_activity(logs):
    night_logs = [log for log in logs if int(log[0][11:13]) < 6 ]
    return night_logs