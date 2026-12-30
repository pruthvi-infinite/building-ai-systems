"""Shared helpers for turning HTTP failures into useful tool results."""
import requests

def describe_request_error(provider: str, exc: Exception) -> str:
    if isinstance(exc, requests.exceptions.Timeout):
        return f"{provider} request timed out. Please try again later."
    if isinstance(exc, requests.exceptions.HTTPError):
        response = exc.response
        status = response.status_code if response is not None else "unknown"
        if status in (403, 429):
            headers = response.headers if response is not None else {}
            reset = headers.get("X-RateLimit-Reset")
            retry_after = headers.get("Retry-After")
            if status == 403 and headers.get("X-RateLimit-Remaining") != "0" and not retry_after:
                return f"{provider} returned HTTP 403 Forbidden. Check access permissions or provider restrictions."
            details = []
            if retry_after: details.append(f"Retry-After: {retry_after}")
            if reset: details.append(f"rate-limit reset epoch: {reset}")
            suffix = f" ({'; '.join(details)})" if details else ""
            return f"{provider} rate limit reached (HTTP {status}). Stop retrying and wait before trying again{suffix}."
        if status == 401:
            return f"{provider} authentication failed (HTTP 401). Check the configured API key/token."
        if status == 404:
            return f"{provider} resource was not found (HTTP 404). Verify the requested name or identifier."
        return f"{provider} returned HTTP {status}. Check the request and provider status."
    if isinstance(exc, requests.exceptions.RequestException):
        return f"{provider} network request failed: {type(exc).__name__}."
    return f"{provider} returned an unexpected error: {type(exc).__name__}."
