import json
import os

class Settings:
    DEFAULTS = {
        "bind_host": "127.0.0.1",
        "bind_port": 8888,
        "max_clients": 10,
        "listen_backlog": 100,
        "blocklist_path": "config/blocked_domains.txt",
        "log_path": "logs/proxy.log"
    }

    @staticmethod
    def read(path: str):
        if not os.path.exists(path):
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w") as f:
                json.dump(Settings.DEFAULTS, f, indent=4)
            return Settings.DEFAULTS.copy()

        try:
            with open(path, "r") as f:
                user_cfg = json.load(f)
            cfg = Settings.DEFAULTS.copy()
            cfg.update(user_cfg)
            return cfg
        except Exception:
            return Settings.DEFAULTS.copy()
