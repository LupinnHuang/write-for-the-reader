"""Check the portable plugin and optionally prepare two reproducible ZIPs."""

import argparse
import hashlib
import json
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "write-for-the-reader"
MARKET = ".agents/plugins/marketplace.json"
PREFIX = f"plugins/{NAME}/"
SKILL = f"skills/{NAME}/"
COMPONENTS = (
    "plugin.json",
    ".codex-plugin/plugin.json",
    SKILL + "SKILL.md",
    SKILL + "agents/openai.yaml",
)
SOURCE = (
    MARKET, "LICENSE", "README.md", "README.en.md",
    "install-windows.cmd", "tools/check.py",
) + tuple(PREFIX + path for path in COMPONENTS)


def require(value, message):
    if not value:
        raise ValueError(message)


def read(path):
    file = ROOT / path
    require(file.resolve().is_relative_to(ROOT), f"External path: {path}")
    require(not file.is_symlink(), f"Unexpected link: {path}")
    return file.read_text(encoding="utf-8")


def check():
    for path in SOURCE:
        data = read(path)
        require(data.strip() and not data.startswith("\ufeff"), path)
    marketplace = json.loads(read(MARKET))
    require(marketplace["name"] == "reader-tools", "Unexpected marketplace name")
    entry, = marketplace["plugins"]
    require(entry["name"] == NAME, "Plugin name differs from the catalog")
    require(entry["source"] == {"source": "local", "path": "./" + PREFIX[:-1]},
            "Wrong plugin path")
    require(entry["policy"]["installation"] == "AVAILABLE", "Unexpected policy")

    plugin = json.loads(read(PREFIX + COMPONENTS[0]))
    compat = json.loads(read(PREFIX + COMPONENTS[1]))
    require(plugin["name"] == NAME and plugin["license"] == "MIT", "Identity mismatch")
    require(re.fullmatch(r"\d+\.\d+\.\d+", plugin["version"]), "Invalid version")
    require(plugin["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
            "Unexpected schema")
    require(compat["skills"] == "./skills/", "Incorrect skills path")
    for key in ("name", "version", "description", "license", "repository", "author", "keywords"):
        require(compat[key] == plugin[key], f"Manifests disagree about {key}")
    require(plugin["extensions"] == {"com.openai": {"interface": compat["interface"]}},
            "Inconsistent interface")
    present = {p.relative_to(ROOT / PREFIX).as_posix()
               for p in (ROOT / PREFIX).rglob("*") if p.is_file()}
    require(present == set(COMPONENTS), f"Unexpected plugin files: {present ^ set(COMPONENTS)}")
    header, sep, body = read(PREFIX + COMPONENTS[2]).partition("\n---\n")
    require(header.startswith("---\n") and sep and body.strip(), "Missing skill text")
    require(f"name: {NAME}" in header.splitlines(), "Incorrect skill name")
    require(re.search(r"^description: \S", header, re.M), "Missing description")
    ui = read(PREFIX + COMPONENTS[3])
    require("$" + NAME in ui and "allow_implicit_invocation: true" in ui,
            "Check skill prompt and invocation policy")
    for doc in ("README.md", "README.en.md"):
        for link in re.findall(r"\]\(([^)]+)\)", read(doc)):
            if not link.startswith("https://"):
                require((ROOT / link).exists(), f"Broken link in {doc}: {link}")
    return plugin["version"]


def pack(path, files):
    path.parent.mkdir(exist_ok=True)
    items = {}
    for target, source in files.items():
        text = read(source)
        if source.endswith(".cmd"):
            text = text.replace("\n", "\r\n")
        items[target] = text.encode("utf-8")
    with zipfile.ZipFile(path, "w") as archive:
        for target in sorted(items):
            info = zipfile.ZipInfo(target)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, items[target], compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(path) as archive:
        require(archive.testzip() is None, "Corrupt ZIP")
        require(sorted(archive.namelist()) == sorted(items), "Incorrect ZIP contents")
        for name, data in items.items():
            require(archive.read(name) == data, f"Mismatch: {name}")
    print(f"{path.name}  sha256={hashlib.sha256(path.read_bytes()).hexdigest()}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pack", action="store_true", help="also build ZIP packages")
    options = parser.parse_args()
    version = check()
    print(f"{NAME} {version}: checks passed")
    if options.pack:
        folder = f"{NAME}-{version}"
        pack(ROOT / "dist" / f"{folder}.zip", {f"{folder}/{p}": p for p in SOURCE})
        portable = {p: PREFIX + p for p in COMPONENTS}
        portable["LICENSE"] = "LICENSE"
        pack(ROOT / "dist" / f"{folder}-plugin.zip", portable)
