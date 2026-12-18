# SolanaOS on Rattle: migration slice 1

This directory starts a staged port in the existing Rattle fork. It does not
replace the Go daemon or the existing Lean control API. No network, clocks,
wallets, credentials, trades, signing or broadcasts are involved.

## Ported: credential-expiry decision

The pure function receives a presence bit and two signed i64 timestamps on
the same time scale. The adapter must map Go's zero time to absence before
converting timestamps and reject out-of-range inputs; that adapter does not
exist here. Unset expiry and equality remain valid; expiration is strictly
after the boundary. The function never reads or accepts token strings.

Reference: [SolanaOS Go auth](https://github.com/x402agent/SolanaOS/blob/eee76da8b24912c0570445db46b0c775e58e7f8a/pkg/auth/auth.go)
and its [Lean model](https://github.com/x402agent/SolanaOS/blob/eee76da8b24912c0570445db46b0c775e58e7f8a/lean/SolanaOS/Auth.lean).
The test oracle copies the pinned MIT-licensed Lean module and keeps its
notice; newly written port code follows the Rattle fork's Apache-2.0 license.

From the repository root, using Lean 4.36.0 and Rust:

```sh
python3 solanaos/tests/parity.py
```

The harness compiles the Rattle function body as Rust, removing only its
contracts and totality marker, and compares outputs against the Lean oracle.
This is not a check of the Rattle binary or its proof obligations.

Once the fork's documented Rattle bootstrap succeeds, run from `rattle/`:

```sh
bazel build //solanaos/expiry:expiry
```

The four contracts are candidates pending the native Rattle build. Do not
use this port to make production authentication decisions yet.

## Migration order

1. Close the native build/proof gate for expiry. Then port read-only request
   classification and state codecs with explicit input limits.
2. Use shared synthetic vectors to compare each proposed WIP port with the
   Go implementation and its Lean model; verify router Unicode and first-match
   semantics before swapping any app behavior.
3. Keep HTTP, OAuth, storage, providers and mobile integrations in adapters
   until their interfaces and failure semantics are independently checked.
   Wallet, execution, and deployment remain out of scope for this slice.
