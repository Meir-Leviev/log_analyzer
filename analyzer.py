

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


def night_activity(logs):
    night_logs = [log[1] for log in logs if int(log[0][11:13]) < 6 ]
    return night_logs

def filter_high_risk_ips(sus_dict):
    my_dict = sus_dict.copy()
    for key in sus_dict:
        inner = my_dict[key]
        if len(inner) < 2:
            del my_dict[key]
    return my_dict