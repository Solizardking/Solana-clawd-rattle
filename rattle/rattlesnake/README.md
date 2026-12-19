# rattlesnake on Rattle (vendored)

This directory vendors the proved sBPF virtual machine from
[BastianMIllan/rattlesnake](https://github.com/BastianMIllan/rattlesnake) at commit
`e1e64daaab56727fb781c96eefd8a75c8b6f721a`. See [`UPSTREAM.md`](UPSTREAM.md) for the pin and
the list of local edits, and [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE) for the Apache-2.0
license and attribution (including solana-sbpf and Agave 4.3.2, which the specification was
written from).

## What is vendored

| Path | What it holds |
|---|---|
| [`vm/src/lib.rt`](vm/src/lib.rt) | The sBPF v0/v3 interpreter and load-time verifier. Public API: `run`, `run_table`, `verify`, `Outcome`, `State`, `Region`, `Func`, `Table`. |
| [`vm/specs/`](vm/specs) | The AnTT specification (`Spec.antt`), its tests (`Tests.antt`) and `Lib.antt`. |
| [`vm/proofs/`](vm/proofs) | 13 `.antt` proof files: `Lib`, `Invariants`, `Loops`, `Reading`, `Memory`, `Calls`, `Fast`, `Syscalls`, `Sha`, `Search`, `Order`, `Bulk`, `Lists`. |
| [`runner/`](runner) | The command-line runner around the VM: ELF loader (`src/elf.rt`) and test-case reader (`src/main.rt`). |

Together these are 16 `.antt` files (3 in `specs/`, 13 in `proofs/`) and 3 `.rt` files.
Each folder also keeps its upstream `README.md`.

## Limits

- Eleven syscalls are modeled, with Agave's costs and checks: `abort`, `sol_panic_`,
  `sol_log_`, `sol_log_64_`, `sol_log_compute_units_`, `sol_log_pubkey`, `sol_memcpy_`,
  `sol_memmove_`, `sol_memset_`, `sol_memcmp_` and `sol_sha256`.
- A run that reaches any other syscall, including CPI and the account syscalls, stops with
  `NotModeled`. This is an offline research VM, not a full SVM: it has no runtime, accounts
  model, wallet, signing or RPC surface.
- It needs x86-64 Linux with AVX2, like Rattle itself.
- Upstream describes itself as a research project that has not been audited and is not meant
  to run in production. The same applies here.

## Deferred

Upstream's `agave/` (the Agave 4.3.2 harness) and `difftest/` (case generators and
differential tests), plus `bench/`, are not included. `agave/` and `difftest/` are Rust
crates that use edition 2024 (Rust 1.97 or later) and link Agave 4.3.2 and solana-sbpf 0.32.
They are left for a follow-up PR. Until then, the differential results in upstream's README
(0 differences against Agave 4.3.2) are upstream's own and have not been reproduced here.

## Building

Once this fork's documented Rattle bootstrap has produced the compiler, run from `rattle/`:

```sh
bazel build //rattlesnake/vm //rattlesnake/vm:vm.tests //rattlesnake/runner
```

Building `//rattlesnake/vm` checks every proof in `vm/`; the build fails if any proof does
not check.

**Native Rattle build and proofs are pending.** As with `solanaos/`, nothing here has been
built or proof-checked with the Rattle compiler in this fork yet, because the bootstrap was
not run for this change. The `.rt` and `.antt` files are unchanged from upstream, and the
Bazel labels were adjusted by inspection only.
