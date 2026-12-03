"""LAB 6: auth, scoping, observability. Check with:  python check.py 6

TEACHING TOKENS ONLY (HMAC-signed JSON). In production use a real OAuth 2.1
authorization server and a maintained JWT library. Never roll your own."""
import base64, hashlib, hmac, json, time, uuid

SECRET = b"lab-only-secret"
REQUIRED_SCOPE = {"get_order": "orders:read", "refund_order": "orders:refund"}
SENSITIVE = {"token", "password", "email", "authorization"}

def mint(sub, aud, scopes, ttl=300, now=None):
    claims = {"sub": sub, "aud": aud, "scope": " ".join(scopes), "exp": (now or time.time()) + ttl}
    body = base64.urlsafe_b64encode(json.dumps(claims).encode()).decode()
    return body + "." + hmac.new(SECRET, body.encode(), hashlib.sha256).hexdigest()

def authorize(token, tool, audience, now=None):
    """Return (status, claims_or_None):
    401 bad signature / malformed / expired / wrong audience
    403 valid token that lacks the tool's scope, or a tool with no scope rule (deny by default)
    200 allowed"""
    # TODO: verify signature first (hmac.compare_digest), then exp, aud, scope
    raise NotImplementedError('TODO')

def redact(args):
    """Copy of args with SENSITIVE keys (any letter case) replaced by "[redacted]",
    including inside nested dicts."""
    # TODO: recurse over the dict
    raise NotImplementedError('TODO')

def traced_call(log, token, tool, args, fn, audience="bookshop", trace_id=None):
    """Authorize, run fn(**args), and ALWAYS append exactly one record to log:
    {"trace_id", "tool", "user" (sub or None), "args" (redacted),
     "outcome": "ok"|"denied"|"error", "ms": float}
    Return fn's result. Raise PermissionError when denied; re-raise tool errors."""
    # TODO: use try/finally so the record is written on every path
    raise NotImplementedError('TODO')
