# Operational evidence logic and OS compatibility

## Why add a second evidence algebra?

Virtual Layer Dynamics already has two distinct mechanisms that should remain distinct:

- **vld.triad.TruthDisposition** is a three-valued Kleene guard result. It is appropriate when one comparison is uncertain because its measured interval overlaps a decision boundary. The signal machine traps an indeterminate branch atomically.
- **vld.logic.Evidence** records positive and negative support independently. It is appropriate when multiple observations, authorities, measurements, or proofs accumulate over time.

The new algebra does not replace the existing K3 branch semantics. It prevents a different loss of information: an absence of evidence and a contradiction must not be represented by the same value.

## Four evidence states

An evidence value is a pair:

\[
E(p)=(s,r)\in\{0,1\}^2
\]

where \(s\) records support for proposition \(p\) and \(r\) records evidence against it.

| Value | Pair | Meaning |
|---|---:|---|
| Neither | (0,0) | No positive or negative evidence |
| Supported | (1,0) | Positive evidence only |
| Refuted | (0,1) | Negative evidence only |
| Conflict | (1,1) | Both positive and negative evidence |

The classical Boolean values embed without loss:

\[
\iota(false)=(0,1),\qquad \iota(true)=(1,0)
\]

Negation swaps the two coordinates. Conjunction and disjunction use the truth-order operations:

\[
E(p\land q)=(s_p\land s_q,\;r_p\lor r_q)
\]

\[
E(p\lor q)=(s_p\lor s_q,\;r_p\land r_q)
\]

Independent evidence accumulates through the knowledge join:

\[
E_1\sqcup_k E_2=(s_1\lor s_2,\;r_1\lor r_2)
\]

This merge is commutative, associative, and idempotent. A positive observation merged with a negative observation becomes Conflict; neither observation is silently overwritten.

## Operational admission and legacy projection

The current algebra offers a deliberately small evidence disposition:

| Evidence | Disposition |
|---|---|
| Support only | ALLOW candidate |
| Refutation only | DENY candidate |
| Neither | DEFER |
| Conflict | DEFER |

This is not yet a kernel authorization decision. The word candidate is deliberate: support may be mathematically present but not authentic, fresh, relevant, or issued by an authority entitled to act.

Before a result can authorize a system effect, a separate effect-admission contract must verify at least:

1. The issuing principal and capability are authenticated and currently valid.
2. The operation identity, inputs, and target state revision are bound to the decision.
3. The evidence source and its revision satisfy the operation's policy.
4. Resource budgets and declared invariants are checked against the actual commit state.
5. The state owner accepts the change through the receiver-owned compare-and-swap / commit protocol.

The Boolean compatibility projection is intentionally conservative: only an ALLOW candidate maps to true. Both unknown and conflict map to false at a Boolean-only boundary, while remaining distinct inside the richer system. This projection is a compatibility rule, not a substitute for the authority checks above.

The Evidence object has no implicit Python truth value. A caller must use admission() or legacy_projection() explicitly. This prevents an accidental conditional from granting access.

A K3 adapter exists because the current signal machine already understands TRUE, FALSE, and INDETERMINATE. It maps both Neither and Conflict to INDETERMINATE, which is explicitly lossy. Keep the original four-valued evidence whenever decisions may be revisited or audited.

## Cross-repository machinery to compose

The OS direction should compose existing components through contracts rather than duplicate their responsibilities.

| Repository | Existing machinery | Role in the OS construction |
|---|---|---|
| [VL-Math](https://github.com/VL-utility/VL-Math) | Observer, representation, action-sufficiency, quotient and transformation proofs | Formal semantics and conservative-extension theorems |
| [VL-Buildout](https://github.com/VL-utility/VL-Buildout) | Exact observer quotients, weighted residuals, solution-space generation, diagnostic constraints, resource costs | Candidate generation, state compression, hard-constraint rejection |
| [Virtual Layer Dynamics](https://github.com/VL-utility/Virtual-Layer-Dynamics) | K3 guards, typed instruction footprints, atomic trap rollback, multi-domain arithmetic, quorum sessions, HeadlessOS | Executable runtime and state-transition implementation |
| [Virtual-Ground-Interpreter](https://github.com/VL-utility/Virtual-Ground-Interpreter) | Typed task IR, persistent signal-valued registers and memory, observer reframing, indeterminate-branch refusal | Signal-valued instruction semantics; its active runtime is already consolidated into VLD's signal layer |
| [Navigable-Compute](https://github.com/VL-utility/Navigable-Compute) | Independently checked Boolean certificates, adaptive attention, retained observation evidence, reflective cost-aware routing | Search and proof-certificate production; not final execution authority |
| [The-Virtual-Layer](https://github.com/VL-utility/The-Virtual-Layer) | Exact action refinement, causal state access, execution contracts, authority and trust lifecycle, Rust/WASM and RV32 adapters | Typed effect boundary and portable realization |
| [E-CPU](https://github.com/VL-utility/E-CPU) | Computational Grounds, structural memory, receiver-owned hypervisor authority, quorum continuity, generated Grounds | Resource/authority lineage and structural execution |
| [VL-K](https://github.com/VL-utility/VL-K) | Conventional POSIX host path, process supervisor, portable guest execution, memory and filesystem interfaces | Initial compatibility host for unmodified applications |
| [FileVisor](https://github.com/VL-utility/FileVisor) | Source/revision-pinned I/O, append-only journal, operation lifecycle, resumable sessions | Durable external I/O and effect coordination where the effect owner supports it |
| [Structural Vision](https://github.com/VL-utility/Structural-Vision) | Source-linked observations, modality adapters, provenance, predictive observation and active attention | Evidence ingestion and representation of the surrounding machine state |
| [R-CPU](https://github.com/VL-utility/R-CPU) | Measured physical signals, uncertainty bounds and refusal gates | Optional sensor/physical-computation input; observations remain separate from authority |
| [Algosolve](https://github.com/VL-utility/Algosolve) | Geometry-guided candidate strategies and independent witness verification | Optional planning/search engine, with all proposed effects checked by the trusted path |
| [VL-I](https://github.com/VL-utility/VL-I) | Source-admitted model Grounds and qualified neural execution | Model/service worker; not required by the minimal kernel |

The other large formalization collections in the account are research inputs, not runtime dependencies. Any theorem imported from them must carry its exact source revision and axiom/dependency audit.

## Proposed operating-system composition

1. **Evidence plane:** sources, observations, measurements, proofs, uncertainty and conflicting reports are retained with provenance.
2. **Ground plane:** a versioned typed state-space describes registers, memory, processes, devices, resource capacities, and admitted operations.
3. **Reasoning plane:** observers and planners generate candidate transitions; exact certificates and invariant checks qualify them.
4. **Authority plane:** capabilities, source freshness, resource budgets, operation identity, and receiver-owned commit rules govern effects.
5. **Realization plane:** VLD and VL-K execute admitted work. Existing programs remain inside the conventional host/guest path until a replacement has passed compatibility tests.

The Boolean adapter belongs at the existing interface boundary. It must not discard richer evidence in the internal state or silently turn an unresolved operation into success.

## Initial verification gates

- Exhaustively test all four evidence values and all pairs for conjunction, disjunction, negation, and knowledge join.
- Prove in Lean that the Boolean embedding preserves negation, conjunction, and disjunction, and that its legacy projection round-trips.
- Show that unknown and conflict are different internally, but neither grants a Boolean-only operation.
- Prove resource allocation preserves the declared memory-capacity invariant.
- Next, formalize state transitions and prove observational equivalence for the legacy Boolean subset.
- Only then attach the logic to a real process/resource scheduler and route selected decisions through VL-K's host boundary.
