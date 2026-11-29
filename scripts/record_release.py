"""Record verified release evidence; never create tags, commits, or pushes."""

from datetime import datetime, timezone
from pathlib import Path
import argparse
import json
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
TAG = "v1.0.0"
REPO = "https://github.com/nghiep2405/HOMEWORK-TDTT-GIT"


def git(*args):
    result = subprocess.run(
        ["git", *args], cwd=ROOT, capture_output=True, timeout=60
    )
    if result.returncode:
        raise RuntimeError(result.stderr.decode("utf-8", errors="replace").strip())
    return result.stdout.decode("utf-8").strip()


def text(name):
    return (ROOT / name).read_text(encoding="utf-8-sig")


def verified_release():
    if git("branch", "--show-current") != "main":
        raise RuntimeError("Run from the main branch.")
    if not git("tag", "-l", TAG):
        raise RuntimeError("v1.0.0 does not exist locally. Finish P14, create and push the annotated tag first.")
    if git("cat-file", "-t", TAG) != "tag":
        raise RuntimeError("v1.0.0 must be an annotated tag.")
    if git("status", "--porcelain"):
        raise RuntimeError("Working tree must be clean before recording P15 evidence.")
    head = git("rev-parse", "HEAD")
    commit = git("rev-parse", TAG + "^{commit}")
    if head != commit:
        raise RuntimeError("main HEAD differs from the tagged release. Check the release commit before continuing.")
    object_sha = git("rev-parse", TAG)
    remote_text = git("ls-remote", "--tags", "origin", "refs/tags/" + TAG, "refs/tags/" + TAG + "^{}")
    remote = {line.split()[1]: line.split()[0] for line in remote_text.splitlines()}
    if remote.get("refs/tags/" + TAG) != object_sha or remote.get("refs/tags/" + TAG + "^{}") != commit:
        raise RuntimeError("The remote tag is missing or differs from the local annotated tag.")
    remote_main = git("ls-remote", "--heads", "origin", "refs/heads/main").split()[0]
    if remote_main != head:
        raise RuntimeError("Remote main differs from local main. Synchronize and verify the intended release first.")
    # A commit SHA contains only hex digits, so it is safe in this fixed command.
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise RuntimeError("Invalid commit SHA.")
    ps = r"""
$ErrorActionPreference='Stop'
[Console]::OutputEncoding=[System.Text.UTF8Encoding]::new($false)
$data=Invoke-RestMethod -Uri 'https://api.github.com/repos/nghiep2405/HOMEWORK-TDTT-GIT/actions/runs?per_page=20' -Headers @{Accept='application/vnd.github+json';'User-Agent'='Homework07-release-evidence'} -TimeoutSec 30
$run=$data.workflow_runs | Where-Object {$_.head_sha -eq 'RELEASE_SHA' -and $_.conclusion -eq 'success' -and $_.name -eq 'pages build and deployment'} | Select-Object -First 1
if($null -eq $run){throw 'No successful Pages deployment for the tagged commit. Wait for deployment, then retry.'}
$run | Select-Object id,name,status,conclusion,head_sha,html_url,created_at,updated_at | ConvertTo-Json -Compress
""".replace("RELEASE_SHA", commit)
    proc = subprocess.run(
        ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", ps],
        capture_output=True, timeout=45,
        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
    )
    if proc.returncode:
        raise RuntimeError(proc.stderr.decode("utf-8", errors="replace").strip())
    run = json.loads(proc.stdout.decode("utf-8-sig"))
    previous = json.loads(text("docs/evidence/pages-check.json"))["source_sha"]
    if git("diff", "--name-only", previous, commit, "--", "*.html", "assets"):
        raise RuntimeError("Website source changed since the recorded Pages checks. Recheck the published website first.")
    return {
        "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        "tag": TAG, "tag_object_sha": object_sha, "release_commit": commit,
        "tag_date": git("for-each-ref", "--format=%(taggerdate:iso-strict)", "refs/tags/" + TAG)[:10],
        "tag_url": REPO + "/tree/" + TAG,
        "site_url": "https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/",
        "remote_tag_matches": True, "remote_main_matches": True,
        "workflow_run": run,
        "previous_http_checked_source": previous,
        "website_unchanged_since_http_check": True,
        "remote_tag_output": remote_text,
        "snapshot_scope": "Recorded after tag push and before the P15 evidence commit.",
    }


def record(data):
    updates = {}
    commit = data["release_commit"]
    run = data["workflow_run"]
    tag_link = "[v1.0.0](" + data["tag_url"] + ")"
    deployment = "[deployment phát hành](" + run["html_url"] + ")"
    evidence = [
        "StudyHub v1.0.0 - verified release evidence",
        "Formatting: trailing whitespace omitted; substantive Git output retained.",
        "Checked at UTC: " + data["checked_at_utc"],
        "Release commit: " + commit,
        "Annotated tag object: " + data["tag_object_sha"],
        "Tag URL: " + data["tag_url"],
        "Website: " + data["site_url"],
        "Successful Pages workflow: " + run["html_url"],
        "Verified: local/remote annotated tag objects and dereferenced commits match.",
        "Verified: remote main and successful deployment point to the release commit.",
        "Verified: HTML/CSS are unchanged since the recorded HTTP checks.",
        "", "$ git show --no-patch --format=fuller v1.0.0",
        git("show", "--no-patch", "--format=fuller", TAG),
        "", "$ git ls-remote --tags origin refs/tags/v1.0.0 refs/tags/v1.0.0^{}",
        data["remote_tag_output"],
    ]
    updates["docs/evidence/release.txt"] = "\n".join(evidence)
    updates["docs/evidence/release.json"] = json.dumps(data, ensure_ascii=False, indent=2)
    readme = text("README.md")
    start = readme.index("## Trạng thái")
    end = readme.index("## Nội dung website", start)
    readme = readme[:start] + (
        "## Trạng thái\n\nĐã phát hành " + tag_link + " tại commit `" + commit[:7]
        + "`; annotated tag đã có trên GitHub và " + deployment + " thành công. "
        + "Website có 6 trang; các kiểm tra HTTP/tĩnh được lưu cùng báo cáo. "
        + "Main có thể có thêm commit tài liệu minh chứng sau tag.\n\n"
    ) + readme[end:]
    readme += "\nMinh chứng phát hành: [release.txt](docs/evidence/release.txt), [release.json](docs/evidence/release.json).\n"
    updates["README.md"] = readme
    changelog = re.sub(r"## \[1\.0\.0\] - [^\n]+", "## [1.0.0] - " + data["tag_date"], text("CHANGELOG.md"), count=1)
    changelog = re.sub(r"(?m)^\*\*Trạng thái:\*\*[^\n]+", "**Trạng thái:** Đã phát hành; annotated tag `v1.0.0` đã được push và deployment đúng SHA đã thành công.", changelog, count=1)
    changelog = changelog.split("### Release status", 1)[0] + "### Release status\n\nTag " + tag_link + " trỏ vào `" + commit + "`. Bằng chứng đối chiếu tag và deployment: [release.txt](docs/evidence/release.txt).\n"
    updates["CHANGELOG.md"] = changelog
    report = re.sub(r"(?m)^\*\*Trạng thái:\*\*[^\n]+", "**Trạng thái:** Đã phát hành `v1.0.0`; đã xác minh tag remote và deployment đúng commit.", text("docs/REPORT.md"), count=1)
    start = report.index("### 3.6. Task 6")
    end = report.index("### 3.7.", start)
    report = report[:start] + (
        "### 3.6. Task 6 — Deployment and Release\n\n"
        "**Work completed:** Website được xuất bản từ `main` và `/(root)` với `.nojekyll`. "
        "Annotated tag " + tag_link + " đã được tạo và push, trỏ vào commit `" + commit + "`. "
        + deployment + " của đúng SHA đã thành công. HTML/CSS không đổi so với bản đã đạt kiểm tra HTTP/tĩnh.\n\n"
        "**Evidence:** [Output Git thực tế](evidence/release.txt), [đối chiếu tag/deployment](evidence/release.json), "
        "[kiểm tra Pages](evidence/pages-check.json) và [lịch sử Git](evidence/history.txt). "
        "Ảnh dưới đây ghi deployment đầu tiên; bằng chứng phiên bản phát hành nằm ở URL/SHA nêu trên.\n\n"
        "![Deployment ban đầu và homepage công khai](images/deploy.png)\n\n"
        "**Result:** Đã phát hành `v1.0.0`. Tag giữ tại commit phát hành; tài liệu minh chứng được bổ sung trên `main` sau tag.\n\n"
    ) + report[end:]
    aliases = {
        "nghiep2405": "Nguyễn An Nghiệp",
        "levinhtrong2605-blue": "Lê Vĩnh Trọng",
        "nguyenthienvu9565": "Nguyễn Thiên Vũ",
        "nguyentrongtruc22-ship-it": "Nguyễn Trọng Trực",
        "Nguyen Trong Truc": "Nguyễn Trọng Trực",
        "ldnanh2517": "Lê Đặng Nhựt Anh",
        "Le Dang Nhut Anh": "Lê Đặng Nhựt Anh",
    }
    bootstrap = git("rev-parse", "e52fe01")
    report_rows = []
    report_authors = set()
    entries = git("log", "--reverse", "--no-merges", "--format=%H%x09%an%x09%s", "HEAD", "--", "docs/REPORT.md")
    for line in entries.splitlines():
        sha, author, subject = line.split("\t", 2)
        if sha == bootstrap:
            continue
        name = aliases.get(author, author)
        report_authors.add(name)
        subject = subject.replace("|", r"\|")
        report_rows.append(f"| {name} | [`{sha[:7]}`]({REPO}/commit/{sha}) | {subject} |")
    report_count = len(report_rows)
    if "Lê Vĩnh Trọng" not in report_authors:
        report_rows.append("| Lê Vĩnh Trọng | Chưa có commit REPORT riêng trong snapshot | Tên và nội dung được ghi theo bản tổng hợp |")
    start = report.index("### 3.7. Task 7")
    report = report[:start] + (
        "### 3.7. Task 7 — Project Report\n\n"
        "**Work completed:** Báo cáo có đủ tổng quan, đóng góp và Task 1–7, liên kết tới code, commit, PR/review, conflict, revert và bản phát hành. "
        "Các tên trong bảng nhiệm vụ được phân biệt với tác giả commit thực tế.\n\n"
        "**Evidence:** [Lịch sử REPORT trên GitHub](" + REPO + "/commits/main/docs/REPORT.md), "
        "[history.txt](evidence/history.txt) và bảng commit sau bootstrap dưới đây. Snapshot được chốt tại commit phát hành `" + commit[:7]
        + "`, trước commit bổ sung minh chứng sau tag.\n\n"
        "| Thành viên | Commit REPORT thực tế | Nội dung |\n|---|---|---|\n"
        + "\n".join(report_rows) + "\n\n"
        "**Result:** Có " + str(report_count) + " commit REPORT sau bootstrap từ " + str(len(report_authors))
        + " tác giả trong snapshot, đạt tối thiểu 3 commit báo cáo. "
        + ("Trọng chưa có commit REPORT riêng; tên trong bản tổng hợp không được tính thành commit của người khác. "
           if "Lê Vĩnh Trọng" not in report_authors else "Cả 5 thành viên đã có commit REPORT riêng. ")
        + "Bằng chứng tag/deployment sau phát hành được bổ sung trực tiếp trên `main`; tag giữ nguyên ở commit phát hành.\n"
    )
    updates["docs/REPORT.md"] = report
    audit = json.loads(text("docs/evidence/github-audit.json"))
    audit["release_verification"] = data
    audit["tags"] = [{"name": TAG, "sha": commit, "object_sha": data["tag_object_sha"], "source": "git ls-remote"}]
    audit["tags_checked_at_utc"] = data["checked_at_utc"]
    stored_run = {key: run[key] for key in ["id", "name", "status", "conclusion", "head_sha", "created_at", "updated_at"]}
    stored_run["url"] = run["html_url"]
    audit["workflow_runs"] = [stored_run] + [r for r in audit.get("workflow_runs", []) if r["id"] != run["id"]]
    # Preserve the earlier PR/review snapshot timestamp; this check refreshes release evidence only.
    updates["docs/evidence/github-audit.json"] = json.dumps(audit, ensure_ascii=False, indent=2)
    pages = json.loads(text("docs/evidence/pages-check.json"))
    pages["release_verification"] = {
        key: data[key] for key in ["checked_at_utc", "tag", "release_commit", "website_unchanged_since_http_check"]
    }
    updates["docs/evidence/pages-check.json"] = json.dumps(pages, ensure_ascii=False, indent=2)
    checklist = text("docs/evidence/acceptance-checklist.md")
    checklist = checklist.replace("- Chưa tạo tag `v1.0.0` tại thời điểm kiểm tra.", "- Annotated tag `v1.0.0` đã được đối chiếu local/remote trong minh chứng phát hành.")
    checklist = checklist.replace("tag chưa được tạo.", "tag đã được xác minh riêng trong minh chứng phát hành.")
    checklist += "\n## Kết quả xác minh phát hành\n\nTag " + tag_link + " tại `" + commit + "`; " + deployment + " thành công. [Output đối chiếu](release.txt).\n"
    updates["docs/evidence/acceptance-checklist.md"] = checklist
    history = ["GIT HISTORY SNAPSHOT", "Captured at UTC: " + data["checked_at_utc"],
               "HEAD at capture: " + commit, "Snapshot includes the release tag and predates the P15 evidence commit.", ""]
    for args in [("log", "--graph", "--oneline", "--decorate", "--all"),
                 ("shortlog", "-sne", "--no-merges", "main"),
                 ("log", "--no-merges", "--format=%h | %an | %ae | %s", "main", "--", "docs/REPORT.md"),
                 ("branch", "-r"), ("tag", "-n")]:
        history += ["$ git " + " ".join(args), git(*args), ""]
    updates["docs/evidence/history.txt"] = "\n".join(history)
    for name, content in updates.items():
        content = "\n".join(line.rstrip() for line in content.splitlines()).strip() + "\n"
        (ROOT / name).write_text(content, encoding="utf-8", newline="\n")
    print("Verified tag and deployment; updated release evidence, README, CHANGELOG and REPORT.")
    print("No commit or push was performed. Review the changes and commit P15 yourself.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify prerequisites without writing files.")
    args = parser.parse_args()
    try:
        data = verified_release()
        if args.check:
            print(json.dumps(data, ensure_ascii=True, indent=2))
        else:
            record(data)
    except (RuntimeError, ValueError, OSError, subprocess.SubprocessError) as exc:
        print("Release evidence not recorded: " + str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
