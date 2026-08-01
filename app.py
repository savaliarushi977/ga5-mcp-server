import hashlib

from mcp.server.mcpserver import Context, MCPServer
from mcp.server.transport_security import TransportSecuritySettings

REGISTERED_EMAIL = "22f3002621@ds.study.iitm.ac.in"

server = MCPServer(name="ga5-mcp-server")


def _get_header_ci(headers, name: str):
    if not headers:
        return None
    target = name.lower()
    for k, v in headers.items():
        if k.lower() == target:
            return v
    return None


@server.tool()
def solve_challenge(ctx: Context) -> str:
    """Reads the exam challenge from HTTP headers and returns the first 16 hex
    chars of SHA-256("{challenge}:{normalizedEmail}")."""
    challenge = _get_header_ci(ctx.headers, "X-Exam-Challenge") or ""
    normalized_email = REGISTERED_EMAIL.strip().lower()
    digest = hashlib.sha256(f"{challenge}:{normalized_email}".encode()).hexdigest()
    return digest[:16]


app = server.streamable_http_app(
    transport_security=TransportSecuritySettings(enable_dns_rebinding_protection=False)
)
