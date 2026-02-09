
def get_large_packets(logs) -> list:
    large_packets = [log for log in logs if int(log[-1]) > 5000]
    return large_packets

def tag_traffic_data(logs : list[list]):
    tagged_logs = [(log + ["LARGE"]) if int(log[-1]) > 5000 else (log + ["NORMAL"]) for log in logs ]
    return tagged_logs