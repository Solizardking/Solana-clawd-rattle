# Upstream

This directory vendors part of [BastianMIllan/rattlesnake](https://github.com/BastianMIllan/rattlesnake).

- Upstream repository: https://github.com/BastianMIllan/rattlesnake
- Upstream commit: `e1e64daaab56727fb781c96eefd8a75c8b6f721a`
- License: Apache-2.0 (see [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE), copied unchanged from upstream)
- Vendored paths: `vm/`, `runner/`, `bench/`, `difftest/` and `agave/`

## Local edits

Only the Bazel `BUILD.bazel` files changed. No `.rt` or `.antt` file was changed; every
`.rt` and `.antt` file, both vendored `README.md` files, `LICENSE` and `NOTICE` are
byte-identical to upstream `e1e64da`. All upstream copyright and SPDX headers are kept.

`vm/BUILD.bazel`:

- `load("@rattle//bazel:rules.bzl", "rattle_library")` -> `load("//bazel:rules.bzl", "rattle_library")`
- `deps = ["@rattle//library/std"]` -> `deps = ["//library/std"]`

`runner/BUILD.bazel`:

- `load("@rattle//bazel:rules.bzl", "rattle_binary")` -> `load("//bazel:rules.bzl", "rattle_binary")`
- `"//vm"` -> `"//rattlesnake/vm"`
- `"@rattle//library/std"` -> `"//library/std"`

Upstream loads Rattle as an external module (`@rattle`) from a sibling checkout pinned to
Rattle `3237c1496`. Here the Rattle workspace is `rattle/` itself, whose history starts at
that same commit, so the labels become workspace-relative, in the same form that
`solanaos/` uses (`load("//bazel:rules.bzl", ...)`).

The target names stay `vm` and `runner`. Rattle names a crate's logic modules after its
target name (`--crate-name`, `bazel/proofs.bzl`), not its folder, so the unchanged proofs
that refer to `Rattle.vm.specs.Spec` and `Rattle.vm.crate.proofs.*` still resolve.

The vendored `vm/README.md` and `runner/README.md` still show the upstream labels
`//vm:vm`, `//vm:vm.tests` and `//runner:runner`. In this workspace they are
`//rattlesnake/vm:vm`, `//rattlesnake/vm:vm.tests` and `//rattlesnake/runner:runner`.

`bench/`, `difftest/` and `agave/` contain no `BUILD.bazel` files and were vendored
byte-identical with no edits at all, so the two `BUILD.bazel` files above remain the only
local edits in the vendored tree.

Not vendored: the upstream root files
(`MODULE.bazel`, `.bazelrc`, `.bazelversion`, `.gitattributes`, `.gitignore`, `README.md`, `.github/`).
