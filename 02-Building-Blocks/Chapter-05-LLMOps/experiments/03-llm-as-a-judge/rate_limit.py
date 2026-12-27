import time
import threading

MIN_REQUEST_INTERVAL = 4.5

_last_request_time = 0.0
_lock = threading.Lock()


def wait_for_slot():
    global _last_request_time

    with _lock:
        now = time.monotonic()
        elapsed = now - _last_request_time

        if elapsed < MIN_REQUEST_INTERVAL:
            time.sleep(MIN_REQUEST_INTERVAL - elapsed)

        _last_request_time = time.monotonic()
