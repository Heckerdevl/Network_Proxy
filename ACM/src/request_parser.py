from urllib.parse import urlparse

class RequestParser:
    def parse(self, raw: bytes):
        text = raw.decode(errors="ignore")
        lines = text.split("\r\n")

        if not lines:
            return None

        parts = lines[0].split()
        if len(parts) < 3:
            return None

        method, target, version = parts
        headers = {}

        for line in lines[1:]:
            if not line:
                break
            if ":" in line:
                k, v = line.split(":", 1)
                headers[k.lower()] = v.strip()

        host = None
        port = 80
        path = "/"

        if target.startswith("http"):
            parsed = urlparse(target)
            host = parsed.hostname
            port = parsed.port or (443 if parsed.scheme == "https" else 80)
            path = parsed.path or "/"
        else:
            host_hdr = headers.get("host", "")
            if ":" in host_hdr:
                host, p = host_hdr.split(":")
                port = int(p)
            else:
                host = host_hdr
            path = target

        if not host:
            return None

        return {
            "method": method,
            "host": host,
            "port": port,
            "path": path,
            "line": lines[0]
        }
