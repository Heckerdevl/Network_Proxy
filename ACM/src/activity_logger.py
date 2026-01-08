import logging
import os

class ActivityLogger:
    def __init__(self, logfile: str):
        os.makedirs(os.path.dirname(logfile), exist_ok=True)

        self.log = logging.getLogger("Proxy")
        self.log.setLevel(logging.INFO)
        self.log.handlers.clear()

        fh = logging.FileHandler(logfile)
        ch = logging.StreamHandler()

        fmt = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s",
            "%Y-%m-%d %H:%M:%S"
        )

        fh.setFormatter(fmt)
        ch.setFormatter(fmt)

        self.log.addHandler(fh)
        self.log.addHandler(ch)

    def allowed(self, client, target, line, status, size):
        self.log.info(f"ALLOW {client} -> {target} | {line} | {status} | {size} bytes")

    def denied(self, client, target, line):
        self.log.warning(f"BLOCK {client} -> {target} | {line}")

    def error(self, msg):
        self.log.error(msg)
