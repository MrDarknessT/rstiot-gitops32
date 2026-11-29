import json
import os
import signal
import socket
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


PORT = int(os.environ.get("PORT", "8112"))
STARTED_AT = time.monotonic()
STOP = threading.Event()


def response_for(path, uptime):
    if path == "/health/live":
        return 200, {"status": "alive"}
    if path == "/health/ready":
        if uptime < 2:
            return 503, {"status": "warming_up"}
        return 200, {"status": "ready"}
    if path == "/":
        return 200, {
            "service": "alerts",
            "version": os.environ.get("APP_VERSION", "local"),
            "pod": socket.gethostname(),
            "alert_level": os.environ.get("ALERT_LEVEL", "normal"),
            "message": "alerts are monitored",
        }
    return 404, {"error": "not_found"}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, payload = response_for(self.path, time.monotonic() - STARTED_AT)
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        print("request " + format % args, flush=True)


def stop_server(signum, frame):
    print(f"shutdown signal={signal.Signals(signum).name}", flush=True)
    STOP.set()


def main():
    signal.signal(signal.SIGTERM, stop_server)
    signal.signal(signal.SIGINT, stop_server)
    print(f"startup service=alerts version={os.environ.get('APP_VERSION', 'local')} port={PORT}", flush=True)
    server = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    server.timeout = 0.5
    while not STOP.is_set():
        server.handle_request()
    server.server_close()
    print("shutdown complete", flush=True)


if __name__ == "__main__":
    main()
