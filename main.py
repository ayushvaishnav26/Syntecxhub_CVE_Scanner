from colorama import Fore, init

from core.scanner import scan_target
from core.banner import grab_banner
from core.cve_lookup import search_cves
from core.reporter import print_report, save_json

# Initialize Colorama
init(autoreset=True)

def main():

    # ASCII Banner
    print(Fore.GREEN + r"""

 __             _                 _           _      
/ _\_   _ _ __ | |_ ___  _____  _| |__  _   _| |__   
\ \| | | | '_ \| __/ _ \/ __\ \/ / '_ \| | | | '_ \  
_\ \ |_| | | | | ||  __/ (__ >  <| | | | |_| | |_) | 
\__/\__, |_| |_|\__\___|\___/_/\_\_| |_|\__,_|_.__/  
    |___/                                                                                    
   
        Syntecxhub CVE Scanner
    """)

    target = input(Fore.CYAN + "Enter Target IP/Domain: ")

    print(Fore.CYAN + f"\n[+] Scanning {target}...\n")

    scan_results = scan_target(target)

    final_results = []

    for service in scan_results:

        port = service["port"]

        product = service["product"]
        version = service["version"]

        print(Fore.YELLOW + f"[+] Checking Port {port}")

        banner = grab_banner(target, port)

        cves = search_cves(product, version)

        final_results.append({
            "port": port,
            "service": product,
            "version": version,
            "banner": banner,
            "cves": cves
        })

    print_report(final_results)

    save_json(final_results)

    print(Fore.GREEN + "\n[+] Scan Complete Successfully!")

if __name__ == "__main__":
    main()