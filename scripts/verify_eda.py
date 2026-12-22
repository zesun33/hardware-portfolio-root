#!/usr/bin/env python3
"""Rebuild nine EDA servers from versionable sources and exercise their local npm archives."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SERVERS = dict(
    review="rtl-review",
    verilog="verilog",
    cocotb="cocotb",
    yosys="yosys",
    formal="formal",
    fpga="fpga",
    spice="spice",
    openroad="openroad",
    gds="gds",
)


def command(cwd, *args, env=None, timeout=900):
    proc = subprocess.run(
        args,
        cwd=cwd,
        text=True,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=timeout,
    )
    if proc.returncode:
        raise RuntimeError(f"{cwd.name} {args} failed\n{proc.stdout[-3500:]}")
    return proc.stdout.strip()


def snapshot(src, dest):
    paths = command(
        src, "git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"
    )
    key = hashlib.sha256()
    for name in sorted(filter(None, paths.split("\0"))):
        path = src / name
        if not path.is_file() or name.split("/")[0] in (
            "node_modules",
            "dist",
            "build",
        ):
            continue
        if path.is_symlink() and src not in path.resolve().parents:
            raise ValueError(f"external link: {path}")
        (dest / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, dest / name)
        key.update(
            name.encode() + b"\0" + hashlib.sha256((dest / name).read_bytes()).digest()
        )
    return dict(
        head=command(src, "git", "rev-parse", "HEAD"), tree_sha256=key.hexdigest()
    )


def checked_tap(log):
    counts = {
        key: int(n)
        for key, n in re.findall(
            r"^# (tests|pass|fail|skipped|todo|cancelled) (\d+)$", log, re.M
        )
    }
    if (
        not counts.get("tests")
        or counts.get("pass") != counts["tests"]
        or any(counts.get(key) for key in ["fail", "skipped", "todo", "cancelled"])
    ):
        raise RuntimeError("Incomplete TAP suite: " + str(counts))
    return counts["tests"]


def verify(work, env, report):
    src, packages = work / "source", work / "packages"
    packages.mkdir()
    archives = []
    for key, suffix in SERVERS.items():
        repo = "mcp-" + suffix
        cwd = src / repo
        record = report["repos"][repo] = snapshot(ROOT / repo, cwd)
        command(
            cwd,
            "npm",
            "ci",
            "--ignore-scripts",
            "--no-audit",
            "--no-fund",
            "--prefer-offline",
        )
        command(cwd, "npm", "run", "build")
        record["version"] = json.loads((cwd / "package.json").read_text())["version"]
        for suite, args in [
            ("unit", ["npm", "run", "test:unit"]),
            ("live", ["node_modules/.bin/tsx", "--test", "tests/integration.test.ts"]),
        ]:
            log = command(cwd, *args, env=env)
            (work / f"{repo}-{suite}.log").write_text(log + "\n")
            record[suite] = checked_tap(log)
        name = command(
            cwd,
            "npm",
            "pack",
            "--ignore-scripts",
            "--silent",
            "--pack-destination",
            str(work),
        )
        archive = work / name
        record["tar_sha256"] = hashlib.sha256(archive.read_bytes()).hexdigest()
        archives.append(str(archive))
        print(repo, record["unit"], record["live"], flush=True)
    for name, minimum in (("unit", 101), ("live", 82)):
        if sum(r[name] for r in report["repos"].values()) < minimum:
            raise RuntimeError(f"Fewer than {minimum} {name} tests")
    (packages / "package.json").write_text('{"private":true}\n')
    command(
        packages,
        "npm",
        "install",
        "--ignore-scripts",
        "--no-fund",
        "--no-audit",
        "--prefer-offline",
        *archives,
    )
    app = src / "agentic-asic"
    report["repos"][app.name] = snapshot(ROOT / app.name, app)
    sys.path.insert(0, str(app / "src"))
    from agentic_asic.mcp_client import MCPClientSession

    for kind, base in [
        ("source", src),
        ("packed", packages / "node_modules" / "@zesun33"),
    ]:
        paths = {
            f"MCP_{key.upper()}_PATH": str(base / ("mcp-" + suffix) / "dist/index.js")
            for key, suffix in SERVERS.items()
        }
        tools = report[kind] = {}
        for key, suffix in SERVERS.items():
            client = MCPClientSession(
                ["node", paths[f"MCP_{key.upper()}_PATH"]], cwd=str(work), env=env
            )
            try:
                tool = next(
                    t["name"]
                    for t in client.list_tools()
                    if t["name"].endswith("_toolchain_info")
                )
                info = client.call_tool(tool, {"cwd": str(work)})
                if (
                    not isinstance(info, dict)
                    or not info
                    or info.get("errors")
                    or info.get("success") is False
                ):
                    raise RuntimeError(f"Invalid {key} toolchain: {info}")
                tools[key] = info
            finally:
                client.close()
        log = command(
            app,
            "bash",
            "scripts/verify.sh",
            env=dict(env, **paths, ASIC_EXPLICIT_SERVERS="1"),
        )
        (work / (kind + ".log")).write_text(log + "\n")
        counts = re.findall(r"Ran (\d+) tests?", log)
        if len(counts) != 2 or min(map(int, counts)) == 0 or "skipped=" in log:
            raise RuntimeError(f"Missing {kind} ASIC tests")
        report[kind + "_asic_tests"] = list(map(int, counts))
        print(kind, "9 live toolchains and ASIC suites", counts, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--pdk", type=Path, required=True, help="Volare revision containing sky130A"
    )
    parser.add_argument(
        "--out",
        type=Path,
        required=True,
        help="new directory for clean builds and evidence",
    )
    args = parser.parse_args()
    work = args.out.resolve()
    work.mkdir(parents=True, exist_ok=False)
    report = dict(
        success=False,
        repos={},
        pdk=(args.pdk / "sky130A/SOURCES").read_text().strip(),
        node=command(work, "node", "--version"),
        npm=command(work, "npm", "--version"),
        images={},
    )
    try:
        shutil.copytree(args.pdk, work / "pdk", symlinks=True)
        env = dict(os.environ, PDK_ROOT=str(work / "pdk"), PYTHONDONTWRITEBYTECODE="1")
        for key in SERVERS.values():
            image = {
                "verilog": "verilog",
                "rtl-review": "verilog",
                "cocotb": "verilog",
                "spice": "spice",
                "fpga": "fpga",
            }.get(key, "asic")
            prefix = "MCP_" + key.upper().replace("-", "_")
            env[prefix + "_PDK_ROOT"] = str(work / "pdk")
            ref = env[prefix + "_IMAGE"] = (
                "ghcr.io/zesun33/"
                + image
                + (":latest" if image == "spice" else ":v0.2.0")
            )
            report["images"][ref] = command(
                work,
                "podman",
                "image",
                "inspect",
                "--format",
                "{{.Digest}} {{.Id}}",
                ref,
            )
        verify(work, env, report)
        report["success"] = True
    finally:
        (work / "manifest.json").write_text(json.dumps(report, indent=2) + "\n")
