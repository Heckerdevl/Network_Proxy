import os
import ipaddress

class AccessController:
    def __init__(self, rule_file: str):
        self.rule_file = rule_file
        self.domains = set()
        self.ips = set()
        self.suffixes = []
        self.last_update = 0
        self._load_rules()

    def _load_rules(self):
        if not os.path.exists(self.rule_file):
            os.makedirs(os.path.dirname(self.rule_file), exist_ok=True)
            open(self.rule_file, "w").close()

        self.domains.clear()
        self.ips.clear()
        self.suffixes.clear()

        with open(self.rule_file) as f:
            for line in f:
                rule = line.strip().lower()
                if not rule or rule.startswith("#"):
                    continue
                try:
                    ipaddress.ip_address(rule)
                    self.ips.add(rule)
                except ValueError:
                    if rule.startswith("*."):
                        self.suffixes.append(rule[2:])
                    else:
                        self.domains.add(rule)

        self.last_update = os.path.getmtime(self.rule_file)

    def refresh_if_needed(self):
        if os.path.getmtime(self.rule_file) > self.last_update:
            self._load_rules()

    def blocked(self, host: str) -> bool:
        host = host.lower()

        if host in self.domains or host in self.ips:
            return True

        for s in self.suffixes:
            if host.endswith("." + s) or host == s:
                return True

        return False
