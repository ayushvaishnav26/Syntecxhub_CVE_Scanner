import json
from datetime import datetime
from tabulate import tabulate

def print_report(results):

    table = []

    for item in results:

        for cve in item["cves"]:

            table.append([
                item["port"],
                item["service"],
                item["version"],
                cve["id"],
                cve["severity"]
            ])

    print(tabulate(
        table,
        headers=["Port", "Service", "Version", "CVE", "Severity"],
        tablefmt="grid"
    ))

def save_json(results):

    filename = f"reports/report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

    with open(filename, "w") as f:
        json.dump(results, f, indent=4)

    print(f"\n[+] Report saved: {filename}")