import requests

def search_cves(product, version):

    query = f"{product} {version}"

    url = (
        f"https://services.nvd.nist.gov/rest/json/cves/2.0"
        f"?keywordSearch={query}"
    )

    try:

        response = requests.get(url, timeout=10)

        # Check API Response
        if response.status_code != 200:

            print(f"[!] NVD API Error: {response.status_code}")

            return []

        # Convert Response to JSON
        try:
            data = response.json()

        except Exception:

            print("[!] Failed to Parse JSON Response")

            return []

        cves = []

        vulnerabilities = data.get("vulnerabilities", [])

        # Limit Results
        for vuln in vulnerabilities[:5]:

            cve = vuln.get("cve", {})

            cve_id = cve.get("id", "N/A")

            # Description
            description = ""

            descriptions = cve.get("descriptions", [])

            if descriptions:
                description = descriptions[0].get("value", "")

            # Default Values
            severity = "Unknown"
            cvss_score = "N/A"

            metrics = cve.get("metrics", {})

            # CVSS v3.1
            if "cvssMetricV31" in metrics:

                cvss_data = metrics["cvssMetricV31"][0]["cvssData"]

                severity = cvss_data.get("baseSeverity", "Unknown")

                cvss_score = cvss_data.get("baseScore", "N/A")

            # CVSS v3.0
            elif "cvssMetricV30" in metrics:

                cvss_data = metrics["cvssMetricV30"][0]["cvssData"]

                severity = cvss_data.get("baseSeverity", "Unknown")

                cvss_score = cvss_data.get("baseScore", "N/A")

            # CVSS v2
            elif "cvssMetricV2" in metrics:

                cvss_data = metrics["cvssMetricV2"][0]["cvssData"]

                severity = metrics["cvssMetricV2"][0].get(
                    "baseSeverity",
                    "Unknown"
                )

                cvss_score = cvss_data.get("baseScore", "N/A")

            cves.append({
                "id": cve_id,
                "severity": severity,
                "cvss_score": cvss_score,
                "description": description[:120]
            })

        return cves

    except requests.exceptions.RequestException as e:

        print(f"[!] Request Error: {e}")

        return []

    except Exception as e:

        print(f"[!] Unexpected Error: {e}")

        return []