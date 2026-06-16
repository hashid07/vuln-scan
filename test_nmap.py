import nmap

nm = nmap.PortScanner()

target = "scanme.nmap.org"

print(f"Scanning {target}...")

nm.scan(target, "1-1000")

for host in nm.all_hosts():

    print("\nHost:", host)

    for proto in nm[host].all_protocols():

        print("Protocol:", proto)

        ports = sorted(nm[host][proto].keys())

        for port in ports:

            service = nm[host][proto][port]["name"]

            print(
                f"Port: {port} | Service: {service}"
            )