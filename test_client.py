import asyncio
import hashlib
import secrets
import time

import httpx
from mcp.client.session import ClientSession
from mcp.client.streamable_http import streamable_http_client

URL = "http://localhost:8199/mcp"
EMAIL = "22f3002621@ds.study.iitm.ac.in"


async def main():
    http_client = httpx.AsyncClient()
    async with streamable_http_client(URL, http_client=http_client) as (read, write):
        async with ClientSession(read, write) as session:
            init_result = await session.initialize()
            print("initialized:", init_result.server_info)

            tools = await session.list_tools()
            names = [t.name for t in tools.tools]
            print("tools:", names)
            assert "solve_challenge" in names, "solve_challenge tool missing!"

            failures = 0
            for i in range(5):
                challenge = secrets.token_hex(16)
                http_client.headers["X-Exam-Challenge"] = challenge
                http_client.headers["X-Exam-Timestamp"] = str(int(time.time() * 1000))

                result = await session.call_tool("solve_challenge", {})
                text = result.content[0].text
                expected = hashlib.sha256(f"{challenge}:{EMAIL.strip().lower()}".encode()).hexdigest()[:16]
                ok = text == expected
                if not ok:
                    failures += 1
                print(f"[{'OK' if ok else 'FAIL'}] call {i+1}: challenge={challenge} got={text} expected={expected}")

            if failures:
                raise SystemExit(f"{failures} call(s) failed")
            print("all 5 calls correct")


asyncio.run(main())
