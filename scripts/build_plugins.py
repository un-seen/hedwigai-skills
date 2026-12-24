#!/usr/bin/env python3
"""Build one installable plugin per job from the skills in plugins/hedwigai/skills.

Each job in plugins/jobs.json becomes plugins/jobs/<skill>/ with the skill, the
hedwigai MCP server, and manifests for Claude Code (.claude-plugin) and Cursor
(.cursor-plugin). plugins/copilot/ carries every job skill for GitHub Copilot.
plugins/pi/ is the npm package pi-hedwigai for the pi coding agent: its
package.json and skills are written here, its index.ts and README.md by hand.
The marketplace files list them all. The skill text is copied, and
changed only for pi (see pi_skill): change plugins/hedwigai/skills/<skill>/SKILL.md and rerun.

    python3 scripts/build_plugins.py          # write
    python3 scripts/build_plugins.py --check  # fail if anything is out of date
"""
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "plugins" / "hedwigai" / "skills"
JOBS = ROOT / "plugins" / "jobs"
COPILOT = ROOT / "plugins" / "copilot"
PI = ROOT / "plugins" / "pi"
REPO = "https://github.com/un-seen/hedwigai-skills"
MCP_URL = "https://mcp.hedwigai.com/"
AUTHOR = {"name": "hedwigai inc", "email": "hello@hedwigai.com", "url": "https://hedwigai.com"}
ICON = ROOT / "plugins" / "hedwigai" / ".claude-plugin" / "icon.png"


def skill_description(skill):
    text = (SKILLS / skill / "SKILL.md").read_text()
    for line in text.splitlines():
        if line.startswith("description:"):
            return json.loads(line[len("description:"):].strip())
    raise SystemExit(f"{skill}: SKILL.md has no description")


def first_sentence(text):
    cut = text.find(". ")
    return text if cut < 0 else text[: cut + 1]


def plugin_description(job):
    return f"{first_sentence(skill_description(job['skill']))} Price: {job['price']}, from the account's credit; new accounts get $2 free. Runs on the hedwigai MCP."


def pi_skill(skill):
    """A skill as pi needs it: pi has a `bash` of its own that runs on the
    user's machine, so hedwigai's is named in full, and connecting is one
    command, because the package already registers the server."""
    text = (SKILLS / skill / "SKILL.md").read_text()
    login = "tell the user to run `/mcp login hedwigai`"
    text = re.sub(r"tell the user to connect hedwigai\b.*?as a remote MCP server\.", lambda m: login + ".", text)
    text = re.sub(r"tell the user how to connect it rather than answering from memory:\n\n(?:- .*\n)+",
                  lambda m: login + " rather than answering from memory.\n", text)
    text = text.replace("`bash`", "`mcp__hedwigai__bash`")
    for left in ("claude.ai/directory", "/plugin "):
        if left in text:
            raise SystemExit(f"{skill}: the pi copy still tells people to connect through another client ({left})")
    return text.encode()


def dump(obj):
    return json.dumps(obj, indent=2, ensure_ascii=False) + "\n"


def wanted():
    """Every generated file, path -> bytes."""
    cat = json.loads((ROOT / "plugins" / "jobs.json").read_text())
    version, jobs = cat["version"], cat["jobs"]
    files = {}
    for job in jobs:
        s = job["skill"]
        if not (SKILLS / s / "SKILL.md").exists():
            raise SystemExit(f"jobs.json names {s}, which has no SKILL.md")
        base = JOBS / s
        desc = plugin_description(job)
        common = {
            "name": s, "displayName": job["title"], "version": version, "description": desc,
            "author": AUTHOR, "homepage": "https://hedwigai.com", "repository": REPO,
            "license": "MIT", "keywords": job["keywords"] + ["hedwigai", "mcp"],
        }
        files[base / ".claude-plugin" / "plugin.json"] = dump({
            "$schema": "https://json.schemastore.org/claude-code-plugin-manifest.json", **common,
            "documentationUrl": f"{REPO}/blob/main/plugins/jobs/{s}/skills/{s}/SKILL.md",
            "supportUrl": f"{REPO}/issues", "privacyPolicyUrl": "https://hedwigai.com/privacy",
            "mcpServers": {"hedwigai": {"type": "http", "url": MCP_URL}},
        }).encode()
        files[base / ".cursor-plugin" / "plugin.json"] = dump({
            **common, "category": job["category"], "logo": "icon.png",
            "skills": "./skills/", "mcpServers": "./mcp.json",
        }).encode()
        files[base / "mcp.json"] = dump({"mcpServers": {"hedwigai": {"type": "http", "url": MCP_URL}}}).encode()
        files[base / "icon.png"] = ICON.read_bytes()
        files[base / "skills" / s / "SKILL.md"] = (SKILLS / s / "SKILL.md").read_bytes()
        files[COPILOT / "skills" / s / "SKILL.md"] = (SKILLS / s / "SKILL.md").read_bytes()
        files[PI / "skills" / s / "SKILL.md"] = pi_skill(s)
    for core in ("hedwigai", "workbook-state"):
        files[COPILOT / "skills" / core / "SKILL.md"] = (SKILLS / core / "SKILL.md").read_bytes()
        files[PI / "skills" / core / "SKILL.md"] = pi_skill(core)
    files[PI / "package.json"] = dump({
        "name": "pi-hedwigai", "version": version,
        "description": "Notes your AI assistants share between sessions, in workbooks you can open and correct, and cited data on companies, markets and people, for pi through the hedwigai MCP.",
        "type": "module",
        "keywords": ["pi-package", "pi-extension", "pi", "mcp", "notes", "note-taking", "memory", "agent-memory", "handoff", "research", "leads", "seo", "sec", "fda", "trade-data", "workbooks", "hedwigai"],
        "pi": {"extensions": ["./index.ts"], "skills": ["./skills"], "image": "https://www.hedwigai.com/logo-512.png"},
        "files": ["index.ts", "skills", "README.md", "LICENSE"],
        "peerDependencies": {"@earendil-works/pi-coding-agent": "*"},
        "homepage": "https://hedwigai.com",
        "repository": {"type": "git", "url": f"git+{REPO}.git", "directory": "plugins/pi"},
        "bugs": {"url": f"{REPO}/issues"},
        "author": AUTHOR, "license": "MIT",
    }).encode()
    files[COPILOT / "plugin.json"] = dump({
        "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
        "name": "hedwigai", "version": version,
        "description": "Notes your AI assistants share between sessions, and cited data, for Copilot through the hedwigai MCP: who raised money, who is hiring, lead lists with checked emails, website traffic, Google rankings, SEC and FDA records, US importers, rents, LLM prices and more, each priced per request from a prepaid credit ($2 free). Results that matter are kept in versioned, schema-checked workbooks.",
        "author": AUTHOR, "homepage": "https://hedwigai.com", "repository": f"{REPO}/tree/main/plugins/copilot",
        "license": "MIT", "keywords": ["mcp", "notes", "memory", "research", "leads", "seo", "sec", "fda", "trade-data", "workbooks"],
    }).encode()
    files[COPILOT / "mcp.json"] = dump({
        "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
        "mcpServers": {"hedwigai": {"type": "streamable-http", "url": MCP_URL}},
    }).encode()

    market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
    keep = [p for p in market["plugins"] if not p["source"].startswith("./plugins/jobs/")]
    market["plugins"] = keep + [
        {"name": j["skill"], "source": f"./plugins/jobs/{j['skill']}", "description": plugin_description(j),
         "category": j["category"], "keywords": j["keywords"]} for j in jobs]
    files[ROOT / ".claude-plugin" / "marketplace.json"] = dump(market).encode()
    files[ROOT / ".cursor-plugin" / "marketplace.json"] = dump({
        "name": "hedwigai", "owner": {"name": AUTHOR["name"], "email": AUTHOR["email"]},
        "metadata": {"description": market["description"], "version": version},
        "plugins": [{"name": j["skill"], "source": f"./plugins/jobs/{j['skill']}", "description": plugin_description(j)} for j in jobs],
    }).encode()
    return files


def main():
    check = "--check" in sys.argv
    files = wanted()
    stale = [p for p, b in files.items() if not p.exists() or p.read_bytes() != b]
    gen_dirs = [JOBS, COPILOT / "skills", PI / "skills"]
    extra = [p for d in gen_dirs if d.exists() for p in d.rglob("*") if p.is_file() and p not in files]
    if check:
        for p in stale + extra:
            print("out of date:", p.relative_to(ROOT))
        sys.exit(1 if stale or extra else 0)
    for p in extra:
        p.unlink()
    for p, b in files.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b)
    print(f"wrote {len(files)} files, removed {len(extra)}")


if __name__ == "__main__":
    main()
