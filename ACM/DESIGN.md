
```md
# Design Document – Forward Proxy Server

## 1. Introduction

The Forward Proxy Server is a network application that intermediates
HTTP and HTTPS traffic between clients and destination servers.
It enforces access control rules and logs all activities.

---

## 2. High-Level Architecture

Client ───▶ Proxy Server ───▶ Destination Server
Client ◀─── Proxy Server ◀─── Destination Server

yaml
Copy code

---

## 3. Major Components

### 3.1 Proxy Core
- Listens on a TCP socket
- Accepts client connections
- Manages request lifecycle

### 3.2 Request Parser
- Extracts HTTP method, host, and port
- Supports absolute and relative URIs

### 3.3 Access Controller
- Loads blocked domains/IPs
- Supports wildcard matching
- Reloads rules dynamically

### 3.4 Logger
- Records all requests
- Differentiates allowed and blocked traffic
- Writes to file and console

### 3.5 Configuration Manager
- Reads JSON configuration
- Provides default values

---

## 4. Concurrency Model

- Semaphore-limited threading
- One thread per client
- Prevents unbounded resource usage

---

## 5. Request Processing Flow

1. Client connects
2. Request is received
3. Request is parsed
4. Access rules are checked
5. Allowed requests are forwarded
6. Responses are streamed back
7. Transaction is logged

---

## 6. Error Handling

- Invalid requests are rejected
- Network errors return 502/504
- Timeouts prevent hanging connections

---

## 7. Limitations

- HTTP/1.x only
- No caching
- No authentication
- No content inspection

---

## 8. Extensibility

Possible future extensions:
- Caching
- Authentication
- Rate limiting
- Monitoring dashboard

---

## 9. Conclusion

The design prioritizes clarity, modularity,
and correctness while demonstrating
core networking concepts.