"""LAB 7: auth, scoping, observability. Check with:  python check.py 7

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
    # >>> SOLUTION: verify signature first (hmac.compare_digest), then exp, aud, scope
    try:
        body, sig = token.split(".")
        good = hmac.new(SECRET, body.encode(), hashlib.sha256).hexdigest()
        if not hmac.compare_digest(sig.encode(), good.encode()):
            return 401, None
        claims = json.loads(base64.urlsafe_b64decode(body))
    except (ValueError, AttributeError):
        return 401, None
    if claims["exp"] <= (now or time.time()) or claims["aud"] != audience:
        return 401, None
    need = REQUIRED_SCOPE.get(tool)
    if need is None or need not in claims["scope"].split():
        return 403, claims
    return 200, claims
    # <<< SOLUTION

def redact(args):
    """Copy of args with SENSITIVE keys (any letter case) replaced by "[redacted]",
    including inside nested dicts."""
    # >>> SOLUTION: recurse over the dict
    return {k: "[redacted]" if k.lower() in SENSITIVE else redact(v) if isinstance(v, dict) else v
            for k, v in args.items()}
    # <<< SOLUTION

def traced_call(log, token, tool, args, fn, audience="bookshop", trace_id=None):
    """Authorize, run fn(**args), and ALWAYS append exactly one record to log:
    {"trace_id", "tool", "user" (sub or None), "args" (redacted),
     "outcome": "ok"|"denied"|"error", "ms": float}
    Return fn's result. Raise PermissionError when denied; re-raise tool errors."""
    # >>> SOLUTION: use try/finally so the record is written on every path
    start = time.perf_counter()
    status, claims = authorize(token, tool, audience)
    record = {"trace_id": trace_id or uuid.uuid4().hex, "tool": tool,
              "user": claims["sub"] if claims else None, "args": redact(args), "outcome": "error"}
    try:
        if status != 200:
            record["outcome"] = "denied"
            raise PermissionError(f"{status} for {tool}")
        result = fn(**args)
        record["outcome"] = "ok"
        return result
    finally:
        record["ms"] = (time.perf_counter() - start) * 1000
        log.append(record)
    # <<< SOLUTION
