"""Reuses plugin's pinned lighthouse@13.5.0 + SSRF guard, keeps full LHR JSON."""
import subprocess, sys

SD = "/Users/fauzanfathurrahman/.claude/plugins/cache/agricidaniel-claude-seo/claude-seo/2.7.1/scripts"
sys.path.insert(0, SD)
import lighthouse_agentic as la  # noqa: E402
from browser_proxy import guarded_proxy  # noqa: E402

url, out, strategy = sys.argv[1], sys.argv[2], sys.argv[3]
with guarded_proxy() as proxy:
    cmd = la.build_local_cmd(
        url,
        strategy=strategy,
        categories=["performance"],
        proxy_url=proxy,
        output_path=out,
    )
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
print(strategy, "rc=", proc.returncode)
if proc.returncode:
    print((proc.stderr or proc.stdout)[-600:])
