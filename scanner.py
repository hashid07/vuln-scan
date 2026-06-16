import nmap
from vuln_checker import check_vulnerability

def scan_target(target):

    results = []

    nm = nmap.PortScanner()
    nm.scan(target, arguments="-sV")

    for host in nm.all_hosts():

        for proto in nm[host].all_protocols():

            for port in nm[host][proto].keys():

                service = nm[host][proto][port]["name"]

                product = nm[host][proto][port].get(
                    "product", ""
                )

                version = nm[host][proto][port].get(
                    "version", ""
                )

                severity, finding = check_vulnerability(
                    product,
                    version
                )

                results.append({
                    "port": port,
                    "service": service,
                    "product": product,
                    "version": version,
                    "severity": severity,
                    "finding": finding
                })

    return results