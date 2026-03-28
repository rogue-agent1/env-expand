#!/usr/bin/env python3
"""env_expand - Expand environment variables in text/files."""
import sys, os, re

def expand(text, env=None, strict=False):
    if env is None: env = os.environ
    def repl(m):
        key = m.group(1) or m.group(2) or m.group(3)
        if key in env: return env[key]
        if strict: raise KeyError(f"Undefined: ${key}")
        return m.group(0)
    return re.sub(r'\$\{([^}]+)\}|\$([A-Za-z_][A-Za-z0-9_]*)|\$\(([^)]+)\)', repl, text)

def parse_env_file(path):
    env = {}
    for line in open(path):
        line = line.strip()
        if not line or line.startswith("#"): continue
        if "=" in line:
            k, v = line.split("=", 1)
            v = v.strip().strip('"').strip("'")
            env[k.strip()] = v
    return env

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description="Expand env vars")
    p.add_argument("input", nargs="?", help="File to expand (stdin if omitted)")
    p.add_argument("--env-file", help="Additional .env file")
    p.add_argument("--strict", action="store_true", help="Error on undefined vars")
    args = p.parse_args()
    env = dict(os.environ)
    if args.env_file: env.update(parse_env_file(args.env_file))
    text = open(args.input).read() if args.input else sys.stdin.read()
    print(expand(text, env, args.strict), end="")
