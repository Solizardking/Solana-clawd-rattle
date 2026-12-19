# Clawd Chain SDK: native units slice

The current Rattle build target is Linux x86-64. This is offline arithmetic,
not an sBPF program, a rewritten validator, or a device/wallet path.

The quotient and remainder mirror the integer split in
[clawd-chain-cluster/src/units.rs](https://github.com/Solizardking/clawd-chain-sdk/blob/57a2abe43ab312dd162a9c77d765c50f66498247/clawd-chain-cluster/src/units.rs).
Decimal formatting, parsing, and the symbol remain with Rust. The existing
SolanaOS expiry slice is unchanged. This crate does not call crypto or RPC.

From the repository's rattle/ directory, after its documented bootstrap:

    bazel build //solanaos/units:units

Native build and proof obligations are pending until a Rattle compiler is
available. A host-oracle fixture is not a proof of the Rattle implementation.
