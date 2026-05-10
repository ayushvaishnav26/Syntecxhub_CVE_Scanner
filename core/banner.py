import socket

def grab_banner(ip, port):
    try:
        s = socket.socket()
        s.settimeout(2)

        s.connect((ip, port))

        s.send(b"HEAD / HTTP/1.1\r\n\r\n")

        banner = s.recv(1024).decode(errors="ignore")

        s.close()

        return banner.strip()

    except:
        return "No Banner"