"""Preview or install a pinned workflow into a project. Never upgrade in place."""

import argparse
import hashlib
import io
import json
from pathlib import Path
import subprocess
import tarfile

ROOT = Path(__file__).resolve().parents[1]


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


def load(commit):
    if commit != git("rev-parse", "HEAD").decode().strip():
        raise ValueError("--commit must match the full commit ID of the workflow checkout")
    data = git("archive", "--format=tar", commit, "--", "distribution.json",
               "skills", "templates", "adapters", "scripts/install.py")
    files = {}
    with tarfile.open(fileobj=io.BytesIO(data)) as archive:
        for item in archive:
            if item.isdir():
                continue
            if not item.isfile():
                raise ValueError(f"Unsupported source entry: {item.name}")
            files[item.name] = archive.extractfile(item).read()
    if files.get("scripts/install.py") != Path(__file__).read_bytes():
        raise ValueError("The installer must match the pinned checkout")
    return json.loads(files["distribution.json"]), files


def destination(root, name):
    path = root / name
    if not path.is_relative_to(root) or ".." in path.parts:
        raise ValueError(f"Invalid destination: {name}")
    current = root
    for part in path.relative_to(root).parts:
        current /= part
        if current.is_symlink() or (current != path and current.exists() and not current.is_dir()):
            raise ValueError(f"Unsafe destination: {current}")
    if path.exists() and (not path.is_file() or path.stat().st_nlink != 1):
        raise ValueError(f"Expected an unshared regular file: {path}")
    return path


def collect(manifest, files, adapters):
    trees = {f"skills/{name}/": f"{manifest['install']['skillsRoot']}/{name}/"
             for name in manifest["skills"]}
    for adapter in adapters:
        if adapter not in manifest["adapters"]:
            raise ValueError(f"Unknown adapter: {adapter}")
        trees[f"adapters/{adapter}/agents/"] = manifest["adapters"][adapter]["roleDirectory"] + "/"
    payload = {}
    for source, dest in trees.items():
        members = {path.removeprefix(source): content for path, content in files.items()
                   if path.startswith(source)}
        if not members or (source.startswith("skills/") and "SKILL.md" not in members):
            raise ValueError(f"Incomplete distribution: {source}")
        payload.update({dest + name: content for name, content in members.items()})
    return payload


def install(args):
    root = args.target.resolve(strict=True)
    if not root.is_dir() or root.is_relative_to(ROOT):
        raise ValueError("Choose a project directory outside the workflow checkout")
    manifest, files = load(args.commit)
    config = manifest["install"]
    adapters = sorted(set(args.adapter))
    payload = collect(manifest, files, adapters)
    if args.github_templates:
        for source, target in config["githubTemplates"].items():
            payload[target] = files[source]
    managed = {destination(root, name): data for name, data in payload.items()}
    profile = destination(root, config["projectWorkflow"])
    entry = destination(root, config["agentEntry"])
    lock = destination(root, manifest["lock"]["path"])
    block = files["templates/agent-entry-block.md"]
    markers = [m.encode() for m in config["entryBlock"].values()]
    old = entry.read_bytes() if entry.exists() else b""
    old.decode("utf-8")  # Refuse to append to a different encoding.
    record = {
        "repository": manifest["repository"], "version": manifest["version"],
        "commit": args.commit, "adapters": adapters,
        "files": {name: hashlib.sha256(data).hexdigest() for name, data in payload.items()},
        "entryBlock": {"path": config["agentEntry"], "sha256": hashlib.sha256(block).hexdigest()},
    }
    print(f"{root}: {manifest['name']} {manifest['version']} @ {args.commit}")
    if lock.exists():
        if json.loads(lock.read_bytes()) != record:
            raise ValueError(f"Different installation: {lock}")
        for path, data in managed.items():
            if not path.exists() or path.read_bytes() != data:
                raise ValueError(f"Missing or modified managed file: {path}")
        if not profile.exists() or block not in old or any(old.count(m) != 1 for m in markers):
            raise ValueError("Missing project profile or modified agent entry block")
        print("Already installed; no changes.")
        return

    if any(m in old for m in markers):
        raise ValueError(f"Unmanaged workflow block: {entry}")
    for path in [profile, *managed]:
        if path.exists():
            raise ValueError(f"Existing file: {path}")
    for skill in manifest["skills"]:
        folder = root / config["skillsRoot"] / skill
        if folder.exists() or folder.is_symlink():
            raise ValueError(f"Existing skill: {folder}")

    print(f"{len(manifest['skills'])} skills; adapters: {', '.join(adapters) or 'none'}")
    if args.github_templates:
        print("GitHub templates:", ", ".join(config["githubTemplates"].values()))
    print(f"Create {len(managed)} managed files, {profile}, {lock}; append block to {entry}")
    if not args.apply:
        print("Preview only. Repeat with --apply to install.")
        return

    managed[profile] = files["templates/project-workflow.md"]
    for path, data in managed.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as output:
            output.write(data)
    with entry.open("ab" if entry.exists() else "xb") as output:
        output.write((b"\n\n" if old else b"") + block)
    with lock.open("x", encoding="utf-8") as output:
        json.dump(record, output, indent=2, sort_keys=True)
        output.write("\n")
    print("Files installed. Complete the project profile and verify runtime controls per INSTALL.md.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("target", type=Path, help="existing project root")
    parser.add_argument("--commit", required=True, help="trusted full workflow commit ID")
    parser.add_argument("--adapter", action="append", default=[], help="repeat for each runtime")
    parser.add_argument("--github-templates", action="store_true",
                        help="also create the GitHub issue and PR templates")
    parser.add_argument("--apply", action="store_true", help="write files after preflight")
    try:
        install(parser.parse_args())
    except (ValueError, OSError, subprocess.CalledProcessError, tarfile.TarError) as exc:
        parser.error(f"{exc}. For manual installation or recovery see INSTALL.md")


if __name__ == "__main__":
    main()
