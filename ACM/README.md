# Forward HTTP Proxy Server (Python)

This project implements a **forward proxy server** that intermediates HTTP and HTTPS
traffic between clients and external servers.  
It is designed to demonstrate **network programming, concurrency, HTTP parsing,
traffic filtering, and logging** using Python sockets.

---

## ✨ Key Capabilities

- HTTP request forwarding
- HTTPS tunneling via CONNECT
- Domain & IP based access control
- Concurrent client handling
- Structured activity logging
- Configurable via JSON

---

## 📁 Project Layout

proxy_project/
├── proxy_main.py
├── settings.py
├── request_parser.py
├── access_control.py
├── activity_logger.py
├── config/
│ ├── proxy_config.json
│ └── blocked_domains.txt
├── logs/
└── docs/

yaml
Copy code

---

## ⚙️ Configuration

Edit `config/proxy_config.json`:

```json
{
  "bind_host": "127.0.0.1",
  "bind_port": 8888,
  "max_clients": 8,
  "listen_backlog": 64,
  "blocklist_path": "config/blocked_domains.txt",
  "log_path": "logs/proxy.log"
}
🚀 Running the Proxy
Windows
bat
Copy code
run_proxy.bat
Linux / macOS
bash
Copy code
chmod +x run_proxy.sh
./run_proxy.sh
🌐 Using the Proxy
HTTP
bash
Copy code
curl -x http://127.0.0.1:8888 http://httpbin.org/get
HTTPS
bash
Copy code
curl -x http://127.0.0.1:8888 https://www.google.com
🔐 Blocking Rules
Edit config/blocked_domains.txt

Copy code
example.com
*.ads.com
192.0.2.10
Blocked requests return HTTP 403.

📝 Logs
Logs are written to:

bash
Copy code
logs/proxy.log
Each entry includes:

Client address

Target host

Request line

Decision (ALLOW / BLOCK)

Response size

🎓 Purpose
This project is intended for academic learning and demonstrates:

Socket-based networking

HTTP protocol behavior

Concurrent system design

Modular software architecture

yaml
Copy code

✔ Entirely new wording  
✔ Matches your rewritten implementation  
✔ Safe for submission :contentReference[oaicite:1]{index=1}

---

# ✅ 3. `DESIGN.md` (rewritten architecture doc)

```md
# Design Specification – Forward Proxy Server

## 1. Overview

The system implements a **forward proxy** that receives client requests,
evaluates access rules, forwards traffic to destination servers, and relays
responses back to clients.

---

## 2. Architectural Model

Client ──▶ Proxy Server ──▶ Target Server
Client ◀── Proxy Server ◀── Target Server

yaml
Copy code

The proxy does not modify payloads; it transparently relays data.

---

## 3. Core Components

### 3.1 ForwardProxy (proxy_main.py)
- Accepts TCP connections
- Controls concurrency via semaphore
- Coordinates request lifecycle
- Handles shutdown signals

### 3.2 RequestParser
- Interprets HTTP request lines
- Extracts destination host and port
- Supports absolute and relative URIs

### 3.3 AccessController
- Loads filtering rules
- Supports domain, IP, and wildcard checks
- Reloads rules dynamically

### 3.4 ActivityLogger
- Records allowed and blocked requests
- Writes logs to file and console

### 3.5 Settings
- Loads configuration from JSON
- Applies defaults if config is missing

---

## 4. Concurrency Strategy

- Semaphore-limited threading model
- One worker thread per client
- Prevents resource exhaustion
- Threads terminate after request completion

---

## 5. Data Flow

1. Client connects to proxy
2. Request is read and parsed
3. Access rules are evaluated
4. If blocked → return 403
5. If allowed → forward to destination
6. Response streamed back to client
7. Transaction logged

---

## 6. Error Handling

- Invalid requests → connection closed
- Destination failure → 502 / 504
- Timeouts prevent hanging sockets

---

## 7. Constraints

- HTTP/1.x only
- No response caching
- No authentication
- No HTTP/2 support

---

## 8. Extensibility

Future improvements may include:
- Response caching
- Authentication
- Rate limiting
- Monitoring dashboard

---

## 9. Conclusion

The design emphasizes **clarity, modularity, and correctness**, making it
well-suited for educational evaluation and extension.