import nmap
from colorama import Fore, init

# Initialize Colorama
init(autoreset=True)

def scan_target(target):

    print(Fore.CYAN + "\n[+] Initializing Nmap Scanner...\n")

    scanner = nmap.PortScanner()

    try:
        # Nmap Scan Arguments
        scanner.scan(
            hosts=target,
            arguments='-sV -T4'
        )

    except Exception as e:
        print(Fore.RED + f"[!] Scan Error: {e}")
        return []

    results = []

    for host in scanner.all_hosts():

        print(Fore.GREEN + f"[+] Host Found: {host}")

        for proto in scanner[host].all_protocols():

            print(Fore.YELLOW + f"[+] Protocol: {proto}")

            ports = list(scanner[host][proto].keys())

            for port in ports:

                service = scanner[host][proto][port]

                port_data = {
                    "port": port,
                    "service": service.get("name", "unknown"),
                    "product": service.get("product", ""),
                    "version": service.get("version", "")
                }

                print(
                    Fore.CYAN +
                    f"[+] Port {port} | "
                    f"Service: {port_data['service']} | "
                    f"Version: {port_data['version']}"
                )

                results.append(port_data)

    print(Fore.GREEN + "\n[+] Port Scanning Completed!\n")

    return results