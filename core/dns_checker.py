import socket

def is_domain_resolvable(url):
    try:
        domain = url.split("//")[-1].split("/")[0]
        socket.gethostbyname(domain)
        return True
    except Exception:
        return False