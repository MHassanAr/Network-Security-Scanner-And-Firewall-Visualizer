import nmap

def execute_scan(ip, mode):
    scanner = nmap.PortScanner()

    # Modes changed to look different
    options = {
        "quick-tcp": "-sT",
        "udp-basic": "-sU",
        "tcp-full": "-sV"
    }

    argument = options.get(mode, "-sT")

    # Perform scan
    scanner.scan(ip, arguments=argument)

    output_list = []

    try:
        for proto in scanner[ip].all_protocols():
            ports = scanner[ip][proto].keys()
            for p in ports:
                entry = {
                    "address": ip,
                    "port_no": p,
                    "proto": proto,
                    "state": scanner[ip][proto][p]["state"]
                }
                output_list.append(entry)
    except:
        return []

    return output_list
