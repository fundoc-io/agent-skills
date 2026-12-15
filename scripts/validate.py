"""Check the release tree, not installed copies or agent behavior. Run from the repo root."""

import json
import re
import subprocess
from pathlib import Path

import yaml


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def read(path):
    return Path(path).read_text(encoding="utf-8")


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate key: {key}")
        result[key] = value
    return result


class Frontmatter(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        return unique(self.construct_pairs(node, deep=deep))


def manifest(path):
    return json.loads(read(path), object_pairs_hook=unique)


def check_release():
    plugin = manifest(".codex-plugin/plugin.json")
    market = manifest(".agents/plugins/marketplace.json")
    entry, = market["plugins"]
    require(market["name"] == plugin["author"]["name"] == "fundoc-io", "Wrong publisher")
    require(entry["name"] == plugin["name"] == "agent-skills", "Wrong plugin ID")
    require(plugin["interface"]["displayName"] == "Agent Skills", "Wrong display name")
    require(entry["source"] == {"source": "local", "path": "./"}, "Expected root plugin")
    require(entry["policy"] == {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
            "Unexpected marketplace policy")
    require(plugin["skills"] == "./skills/" and Path(plugin["skills"]).is_dir(), "Wrong skill root")
    require(plugin["license"] == "Apache-2.0" and Path("LICENSE").is_file(), "Check license")
    version = re.search(r"^## v(\d+\.\d+\.\d+)$", read("CHANGELOG.md"), re.M)
    require(version and version[1] == plugin["version"], "Plugin/changelog version mismatch")
    return plugin["version"]


def check_skill(path, version):
    lines = read(path).splitlines()
    require(lines and lines[0] == "---" and "---" in lines[1:], f"{path}: missing frontmatter")
    end = lines.index("---", 1)
    data = yaml.load("\n".join(lines[1:end]), Loader=Frontmatter)
    require(any(line.strip() for line in lines[end + 1:]), f"{path}: empty instructions")
    require(isinstance(data, dict) and {"name", "description", "license", "metadata"} <= data.keys(),
            f"{path}: missing required release fields")
    name = path.parent.name
    require(data["name"] == name and len(name) <= 64 and
            re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name), f"{path}: invalid name")
    desc = data["description"]
    require(isinstance(desc, str) and desc.strip() and len(desc) <= 1024, f"{path}: description")
    meta = data["metadata"]
    require(data["license"] == "Apache-2.0" and isinstance(meta, dict)
            and meta.get("author") == "fundoc-io" and meta.get("version") == version
            and all(isinstance(s, str) for pair in meta.items() for s in pair),
            f"{path}: check license/metadata")
    for index in ("README.md", "README.zh-CN.md"):
        require(f"[{name}]({path.as_posix()})" in read(index), f"{index}: missing {name}")


def check_links(path, files):
    # This repository uses inline links with relative, unescaped file paths.
    root = Path.cwd()
    boundary = root / "skills" / path.parts[1] if path.parts[0] == "skills" else root
    for link in re.findall(r"\]\(([^)]+)\)", read(path)):
        if link.startswith(("https://", "http://", "#")):
            continue
        relative = link.split("#", 1)[0]
        target = (path.parent / relative).resolve()
        require(not Path(relative).is_absolute() and target.is_relative_to(boundary),
                f"{path}: link escapes its distribution: {link}")
        member = target.relative_to(root)
        require(member in files or (target.is_dir() and any(p.is_relative_to(member) for p in files)),
                f"{path}: missing {link}")


def git_files(*args):
    data = subprocess.check_output(["git", "ls-files", "-z", *args])
    return {Path(name) for name in data.decode().split("\0") if name}


def main():
    ignored = git_files("--cached", "--ignored", "--exclude-per-directory=.gitignore")
    require(not ignored, f"Ignored files in index: {ignored}")
    files = git_files("--cached", "--others", "--exclude-standard")
    require(not any(p in files for p in (Path("plugin.json"), Path(".agents/plugins/plugin.json"))),
            "Conflicting plugin manifests: keep only .codex-plugin/plugin.json")
    version = check_release()
    entries = {p / "SKILL.md" for p in Path("skills").iterdir() if p.is_dir()}
    require(entries and entries == {p for p in files if p.name == "SKILL.md"},
            "Missing or extra SKILL.md outside the expected layout")
    for path in sorted(entries):
        check_skill(path, version)
    for path in sorted(files):
        require(path.is_file() and not path.is_symlink(), f"Missing or linked file: {path}")
        require(not {".execution", ".runs"} & set(path.parts), f"Local output: {path}")
        if path.suffix == ".md":
            check_links(path, files)
    print(f"v{version}: {len(entries)} skills, manifests and local links OK")


if __name__ == "__main__":
    main()
