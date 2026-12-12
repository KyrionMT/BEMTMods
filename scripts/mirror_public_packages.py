"""Mirror public BEMT issue attachments into individually counted release assets.

No submitted code is extracted or executed. Issues remain the authorship source.
"""
import hashlib
import io
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import urllib.request
from urllib.parse import urlsplit
import zipfile

REPO = os.environ["GITHUB_REPOSITORY"]
LIMIT = 25 * 1024 * 1024
EXPANDED_LIMIT = 128 * 1024 * 1024
ATTACHMENT = re.compile(r"https://github\.com/user-attachments/files/([0-9]+)/[\w.%+~-]+\.zip", re.ASCII | re.I)
LINK = re.compile(r"(?:\[[^\]\n]+\]\(([^\s()]+)\)|([^\s<>]+))")
HOSTS = {"github.com", "github-production-user-asset-6210df.s3.amazonaws.com",
         "github-production-repository-file-5c1aeb.s3.amazonaws.com",
         "objects.githubusercontent.com", "release-assets.githubusercontent.com"}

class Redirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        target = urlsplit(newurl)
        if target.scheme != "https" or target.netloc not in HOSTS:
            raise ValueError("Unexpected attachment redirect")
        return super().redirect_request(req, fp, code, msg, headers, newurl)

def gh(*args, check=True):
    return subprocess.run(["gh", *args], check=check, capture_output=True, text=True)

def links(issue):
    if "pull_request" in issue or (issue.get("user") or {}).get("type") != "User":
        return []
    heading, _, body = (issue.get("body") or "").strip().partition("\n")
    if heading.strip() != "### Pacote do Mod":
        return []
    entries = {}
    for line in body.splitlines():
        match = LINK.fullmatch(line.strip())
        url = (match[1] or match[2]) if match else ""
        found = ATTACHMENT.fullmatch(url)
        if found:
            entries.setdefault(found[1], url)
    return list(entries.items())

def validate(payload):
    # Only inspect ZIP members and a bounded nested archive; never extract or run code.
    with zipfile.ZipFile(io.BytesIO(payload)) as outer:
        if sum(item.file_size for item in outer.infolist()) > EXPANDED_LIMIT:
            raise ValueError("Expanded package too large")
        names = outer.namelist()
        if len(names) == 1 and names[0].lower().endswith(".bemtmod"):
            member = outer.getinfo(names[0])
            if member.file_size > LIMIT:
                raise ValueError("Nested package too large")
            with zipfile.ZipFile(io.BytesIO(outer.read(member))) as inner:
                if sum(item.file_size for item in inner.infolist()) > EXPANDED_LIMIT:
                    raise ValueError("Expanded package too large")
                names = inner.namelist()
                if not {"manifest.json", "mod.zip"}.issubset(names):
                    raise ValueError("Not a BEMT publication")
        elif not {"manifest.json", "mod.zip"}.issubset(names):
            raise ValueError("Not a BEMT publication")

def mirror(issue):
    number = issue["number"]
    entries = links(issue)
    if not entries:
        return
    tag = f"bemt-submission-{number}"
    view = gh("release", "view", tag, "--repo", REPO, "--json", "assets", check=False)
    exists = view.returncode == 0
    assets = json.loads(view.stdout)["assets"] if exists else []
    names = {asset["name"] for asset in assets}
    opener = urllib.request.build_opener(Redirect())
    for attachment_id, url in entries:
        if any(name.startswith(f"attachment-{attachment_id}-") for name in names):
            continue
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "BEMTMods-mirror"})
            with opener.open(request, timeout=30) as response:
                data = response.read(LIMIT + 1)
            if len(data) > LIMIT:
                raise ValueError("Package exceeds 25 MiB")
            validate(data)
        except (OSError, ValueError, zipfile.BadZipFile) as error:
            print(f"Issue #{number}, attachment {attachment_id}: {error}")
            continue
        digest = hashlib.sha256(data).hexdigest()
        name = f"attachment-{attachment_id}-{digest}.zip"
        if not exists:
            gh("release", "create", tag, "--repo", REPO, "--target", "main",
               "--title", f"BEMT Mod — publicação #{number}", "--notes",
               f"Arquivos de download da publicação original: https://github.com/{REPO}/issues/{number}",
               "--latest=false")
            exists = True
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary) / name
            target.write_bytes(data)
            gh("release", "upload", tag, str(target), "--repo", REPO)
        names.add(name)
        print(f"Mirrored issue #{number}, attachment {attachment_id}")

def main():
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
    if "issue" in event:
        mirror(event["issue"])
        return
    pages = json.loads(gh("api", "--paginate", "--slurp",
                          f"repos/{REPO}/issues?state=open&per_page=100").stdout)
    for page in pages:
        for issue in page:
            mirror(issue)

if __name__ == "__main__":
    main()
