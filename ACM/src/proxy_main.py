import socket
import threading
import signal
from settings import Settings
from request_parser import RequestParser
from access_control import AccessController
from activity_logger import ActivityLogger

class ForwardProxy:
    def __init__(self, config_path):
        self.cfg = Settings.read(config_path)
        self.guard = AccessController(self.cfg["blocklist_path"])
        self.log = ActivityLogger(self.cfg["log_path"])
        self.active = True
        self.sem = threading.Semaphore(self.cfg["max_clients"])

    def run(self):
        signal.signal(signal.SIGINT, self.stop)

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            s.bind((self.cfg["bind_host"], self.cfg["bind_port"]))
            s.listen(self.cfg["listen_backlog"])
            s.settimeout(1)

            print(f"Proxy running on {self.cfg['bind_host']}:{self.cfg['bind_port']}")

            while self.active:
                try:
                    client, addr = s.accept()
                    if self.sem.acquire(False):
                        threading.Thread(
                            target=self.handle_client,
                            args=(client, addr),
                            daemon=True
                        ).start()
                    else:
                        client.close()
                except socket.timeout:
                    continue

    def handle_client(self, client, addr):
        try:
            data = client.recv(8192)
            parser = RequestParser()
            req = parser.parse(data)
            if not req:
                return

            self.guard.refresh_if_needed()

            if self.guard.blocked(req["host"]):
                self.log.denied(addr, req["host"], req["line"])
                client.sendall(b"HTTP/1.1 403 Forbidden\r\n\r\nAccess Denied")
                return

            with socket.create_connection((req["host"], req["port"])) as server:
                server.sendall(data)
                total = 0
                status = "000"

                while True:
                    chunk = server.recv(4096)
                    if not chunk:
                        break
                    if total == 0:
                        try:
                            status = chunk.decode(errors="ignore").split()[1]
                        except:
                            pass
                    client.sendall(chunk)
                    total += len(chunk)

                self.log.allowed(addr, req["host"], req["line"], status, total)
        except Exception as e:
            self.log.error(str(e))
        finally:
            client.close()
            self.sem.release()

    def stop(self, *_):
        self.active = False
        print("Proxy shutting down...")

if __name__ == "__main__":
    ForwardProxy("config/proxy_config.json").run()
