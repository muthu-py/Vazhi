"""Run live frontend regressions against an isolated local FastAPI instance."""

import os
import socket
import subprocess
import threading
from pathlib import Path
from time import monotonic, sleep
from urllib.request import urlopen

import uvicorn

ROOT = Path(__file__).resolve().parents[2]


def wait_until_ready(origin: str, process: subprocess.Popen[bytes] | None = None) -> None:
    deadline = monotonic() + 20
    while monotonic() < deadline:
        if process is not None and process.poll() is not None:
            raise RuntimeError(f"Vite exited before readiness ({process.returncode})")
        try:
            with urlopen(f"{origin}/api/v1/ready", timeout=0.5) as response:
                if response.status == 200:
                    return
        except OSError:
            sleep(0.05)
    raise RuntimeError(f"Vazhi readiness probe timed out at {origin}")


def exercise_frontend(backend: str) -> int:
    frontend = ROOT / "frontend"
    env = {
        **os.environ,
        "VAZHI_SESSION_TEST_URL": f"{backend}/api/v1/sessions",
        "VAZHI_BACKEND_TARGET": backend,
    }
    result = subprocess.run(
        ["node", "node_modules/vitest/vitest.mjs", "run", "--coverage"],
        cwd=frontend,
        env=env,
        check=False,
    )
    if result.returncode:
        return result.returncode

    with socket.socket() as port_probe:
        port_probe.bind(("127.0.0.1", 0))
        port = port_probe.getsockname()[1]
    origin = f"http://127.0.0.1:{port}"
    print(f"Vazhi browser origin {origin}", flush=True)
    with subprocess.Popen(
        ["node", "node_modules/vite/bin/vite.js", "--port", str(port), "--strictPort"],
        cwd=frontend,
        env=env,
    ) as vite:
        try:
            wait_until_ready(origin, vite)
            return subprocess.run(
                ["node", "node_modules/@playwright/test/cli.js", "test"],
                cwd=ROOT / "tests/e2e",
                env={**env, "VAZHI_BASE_URL": origin},
                check=False,
            ).returncode
        finally:
            if vite.poll() is None:
                vite.terminate()
                try:
                    vite.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    vite.kill()


def main() -> int:
    server = uvicorn.Server(uvicorn.Config("vazhi.main:app", access_log=False, log_level="warning"))
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        backend = f"http://127.0.0.1:{listener.getsockname()[1]}"
        print(f"Vazhi API origin {backend}", flush=True)
        thread = threading.Thread(
            target=server.run,
            kwargs={"sockets": [listener]},
            name="vazhi-test-api",
            daemon=True,
        )
        thread.start()
        try:
            wait_until_ready(backend)
            return exercise_frontend(backend)
        finally:
            server.should_exit = True
            thread.join(timeout=5)
            if thread.is_alive():
                raise RuntimeError("The test API did not shut down")


if __name__ == "__main__":
    raise SystemExit(main())
