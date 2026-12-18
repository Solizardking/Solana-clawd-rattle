#!/usr/bin/env python3
"""Compare the exact Rattle function body (as Rust) against pinned Lean."""
from pathlib import Path
import argparse
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent


def check(lean, rustc):
    # Drop only contracts and the Rattle totality marker. Compile the same body.
    source = ROOT.parent / "expiry/src/lib.rt"
    rust = "\n".join(line for line in source.read_text().splitlines()
                     if line.strip() != "#[total]" and not line.lstrip().startswith("ensures "))
    assert len(re.findall(r"pub fn is_expired\(", rust)) == 1
    adapter = """
use std::io::{self, BufRead};
fn main() {
    for line in io::stdin().lock().lines() {
        let line = line.unwrap();
        let mut words = line.split_whitespace();
        let present: bool = words.next().unwrap().parse().unwrap();
        let expiry: i64 = words.next().unwrap().parse().unwrap();
        let now: i64 = words.next().unwrap().parse().unwrap();
        assert!(words.next().is_none());
        println!("{}", is_expired(present, expiry, now));
    }
}
"""
    reference = subprocess.check_output(
        [lean, "--run", str(ROOT / "expiry_oracle.lean")], text=True, timeout=60).splitlines()
    assert len(reference) == 1352, "unexpected reference coverage"
    pairs = [line.rsplit(" ", 1) for line in reference]
    with tempfile.TemporaryDirectory() as tmp:
        code, exe = Path(tmp) / "parity.rs", Path(tmp) / "parity"
        code.write_text(rust + "\n" + adapter)
        subprocess.run([rustc, "--edition=2024", str(code), "-o", str(exe)],
                       check=True, timeout=60)
        actual = subprocess.check_output(
            [str(exe)], input="\n".join(p[0] for p in pairs) + "\n",
            text=True, timeout=10).splitlines()
    expected = [p[1] for p in pairs]
    if actual != expected:
        if len(actual) != len(expected):
            raise ValueError("row count mismatch")
        for (args, want), got in zip(pairs, actual):
            if got != want:
                raise ValueError(f"parity mismatch for {args}: {got} != {want}")
    print(f"PASS: {len(pairs)} Lean/Rust cases (not a Rattle proof check)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean", default="lean")
    parser.add_argument("--rustc", default="rustc")
    options = parser.parse_args()
    check(options.lean, options.rustc)
