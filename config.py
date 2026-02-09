
def get_sensitive_port(logs) -> list:
    sensitive_ports = [log for log in logs if log[3] in ["22", "23", "3389"]]
    return sensitive_ports