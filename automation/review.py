"""Local pre-publication checks for the Git working set. No network, no staging."""
import hashlib
import re
import subprocess
import sys
from pathlib import Path

sensitive = re.compile(
    r"BEGIN[ ].*PRIVATE KEY|(?:password|token|secret)\s*[:=]\s*\S{5,}|gh[pousr]_\w{20}"
    r"|AKIA[A-Z0-9]{16}|(?:[A-Z0-9]{5}-){4}[A-Z0-9]{5}|[A-Za-z]:\\Users\\"
    r"|[A-Za-z]:[\\/](?:Dai_Hoc|Users)[\\/]|/(?:home|Users)/[^/ ]+/|ssh-ed25519[ ]AAAA|Bearer [\w.-]{12}", re.I)
paths = subprocess.check_output(["git", "ls-files", "-co", "--exclude-standard", "-z"])
files = {Path(f.decode()) for f in paths.split(b"\0") if f}
reviewed_artwork = {
    "assets/architecture.svg": "c5a9d01398be0761761292e05878c0e87b83cd91b7d53bb3cc74b12ba9f5d767",
    "assets/hero.svg": "baa153e37a1f6ebf0619256ee36f90de7f4da33b2a5cb7220e2a7a3fde35d086",
    "assets/metrics.svg": "1ba9856f114e58296336eb766e72a549ae09366e7a5e18fe4b43f0ba8273914d",
    "assets/social-preview.png": "4609801d955649e56ed71406b77f5b968a3cf529c5e80286c36233c093be3acf",
    "assets/social-preview.svg": "6aa021aa34c068e4164f20edbfb618fdbfdadd52a5f5ce2157478fd452a9dcba",
    "assets/stack.svg": "054e04d0526350a220cc63ccf23cdadaa82e6546cfdef1eafb9cbbc377e27a89",
    "assets/workflow.svg": "0a0e8ba50cd127a2a6d296a2f83eeddfc69936c7e513c49184df83bbebbd8cfd",
}
failures = []
for p in sorted(files):
    if p.as_posix() in reviewed_artwork and not p.is_symlink() and p.is_file():
        if hashlib.sha256(p.read_bytes()).hexdigest() != reviewed_artwork[p.as_posix()]:
            failures.append((p, "review replacement artwork"))
        continue
    if p == Path("documentation/soc-monitoring.jpg") and not p.is_symlink() and p.is_file():
        # Require another privacy review whenever the screenshot changes.
        if hashlib.sha256(p.read_bytes()).hexdigest() != "abc70291555159d1610f9b0341a42889cf97d9e2fc1de5ad903f79977b555d13":
            failures.append((p, "review replacement screenshot"))
        continue
    if p.is_symlink() or p != Path("automation/ev-lin.json") and p.suffix.lower() not in ("", ".py", ".txt", ".md", ".csv", ".xml", ".jsonl", ".ndjson"):
        failures.append((p, "inspect file type"))
        continue
    if not p.is_file():
        failures.append((p, "unavailable"))
        continue
    fenced = False
    for i, line in enumerate(p.read_text(encoding="utf-8-sig").splitlines(), 1):
        if sensitive.search(line) or line.rstrip() != line:
            failures.append((p, i))
        if line.startswith("~~~") or line.startswith(chr(96) * 3):
            fenced = not fenced
        if fenced or p.suffix != ".md" or line.startswith("    "):
            continue
        for target in re.findall(r"\]\(([^) #]+)", line):
            if "://" not in target:
                path = (p.parent / target).resolve()
                if not path.is_relative_to(Path.cwd()):
                    failures.append((p, i))
                    continue
                relative = path.relative_to(Path.cwd())
                directory = target.endswith("/") and any(relative in f.parents for f in files)
                if relative not in files and not directory:
                    failures.append((p, i))
for path, reason in failures:
    print(path, reason)
print(f"REVIEW_DONE files={len(files)} findings={len(failures)}")
sys.exit(int(bool(failures)))
