from analyzer import *


def get_external_ip(logs) -> list:
    external_ip = [log[1] for log in logs if not log[1].startswith("192.168") and not log[1].startswith("10.")]
    return external_ip

def get_large_packets(logs) -> list:
    large_packets = [log[1] for log in logs if int(log[-1]) > 5000]
    return large_packets

def get_ports(logs):
    ports = {log[3] : log[4] for log in logs}
    return ports

def get_sensitive_port(logs) -> list:
    sensitive_ports = [log[1] for log in logs if log[3] in ["22", "23", "3389"]]
    return sensitive_ports

def check_ip_suspicion(logs):
    EXTERNAL_IP = get_external_ip(logs)
    SENSITIVE_PORT = get_sensitive_port(logs)
    LARGE_PACKET = get_large_packets(logs)
    NIGHT_ACTIVITY = night_activity(logs)
    sus_dict = {}
    for log in logs:
        ip_address = log[1]
        list_sus = []
        if ip_address in EXTERNAL_IP:
            list_sus.append("EXTERNAL_IP")
        if ip_address in SENSITIVE_PORT:
            list_sus.append("SENSITIVE_PORT")
        if ip_address in LARGE_PACKET:
            list_sus.append("LARGE_PACKET")
        if ip_address in NIGHT_ACTIVITY:
            list_sus.append("NIGHT_ACTIVITY")
        sus_dict[ip_address] = list_sus
    return sus_dict
