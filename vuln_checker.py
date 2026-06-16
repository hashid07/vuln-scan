vuln_db = {

    ("OpenSSH", "7.2"):
        ("HIGH", "Outdated OpenSSH"),

    ("Apache", "2.4.29"):
        ("CRITICAL",
         "Possible CVE-2021-41773")
}

def check_vulnerability(product,
                        version):

    return vuln_db.get(
        (product, version),
        ("INFO", "No known issues")
    )