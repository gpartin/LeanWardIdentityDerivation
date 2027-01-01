# Classical Noether–Goldstone Ward identity

## Finish line and preflight

Derive, in Lean, an exact classical symmetry identity for the canonical V3.7 / v40.5 C19 action. For a stationary or rotating-frame occupied state, establish the corresponding phase-direction zero mode of the full two-field first variation, then connect it to the existing two finite-pitch Goldstone branches without treating their prepared orbit as dynamically selected. A final LeanPool port must exceed 1,000 qualifying lines of substantive proof, pass its verifier, and receive a separate red-team review. The LeanPool new-project freeze and dependency order are external release gates; owner proof development can proceed now.

Required gates: (1) compile checked applications of Noether action invariance and Goldstone live phase-mode results on one compatible action pin; (2) derive an exact first Ward identity for both independent global phases of the finite native action; (3) derive the phase-direction zero-mode identity for the native force at a compatible relative equilibrium, retaining both fields and the area and spring terms; (4) identify the two independent occupied directions and prove the two published gapless branches approach them; (5) audit theorem types, axioms, assumptions, and physical claims; (6) owner verification and downstream LeanPool precheck on an upgraded accepted base.

Disallowed: a hand-inserted zero eigenvalue, an assumed massless particle, a quantum correlation function, a new gauge field or force, an unproved identification of a conserved charge with electric charge, mixing separate occupied histories, or calling a growing native box fixed measured scale. A generic symmetry lemma alone does not complete the action-to-mode chain.

The following discovery pins describe the historical 4.36.0 development at 32fd24f03a6d7f28519200edf4e77b717ceea8fa. The production 4.37.0 closure is pinned in the current manifest:

- C19Core `0604380407f4bf6806e378802ae226bcc0826383`
- LeanNoetherDerivation `9e65a09ad93c69622c6a8d0d4e4b70edbe407df1`
- LeanGoldstoneDerivation `6b3ab6b9c747613d04ad975720037104b0a19b0e`

Historical closest declarations and pins from `c19.py before NEW`:

- C19Core `c4cc12f3c6b4e99cc7c6a2ce7bc9d0134d7729b7`: `C19Core.CoarseGraining.vectorForce_rotate` gives the exact full native force equivariance for a global matter phase. `MatterCharge.phase_variation` gives the infinitesimal matter-phase potential identity. Import and generalize where the full two-field coupling requires it.
- LeanNoetherDerivation `c593fb571d8d64df9ac62181028e6f58efba1474`: `LeanNoether.substrateC19Lagrangian_phase_invariant` gives separate global phase invariance for Psi and chi. It pins older C19Core `08d4e14fc0b26857a08f631224cb58794a5abeae`; the native `C19Core/Action.lean` bytes have no diff between that pin and the selected `c4cc12f` pin. Actual consumer compilation remains required.
- LeanGoldstoneDerivation `f09d589af3185a4defd0c603f5ddede08e913eb8`: `C19Goldstone.matter_phase_exact_derivative`, `chi_phase_exact_derivative`, and `two_classical_phase_branches` give the prepared occupied exact-history first variations and their gapless finite-pitch limits. Its C19Core pin is `c4cc12f`. Reuse, not duplicate, these results. Its growing periodic cycle and counterexample to unique seed selection remain limitations.

Compatibility: all three use native complex C3 Psi/chi and the same action terms. Noether's global action symmetry is general; Goldstone's live zero-mode and finite-pitch convergence use a specific rotating occupied seed. A general stationary-force theorem, if proved, must be separately specialized to that rotating-frame orbit; a static equilibrium cannot be silently substituted. Clock and ruler statements remain native-coordinate only.

## Current proof result and red-team boundary

The owner build now proves the complete full-vector force covariance under two independent unit phases (`full_force_two_phase_ward`), the exact force balance for the published occupied Goldstone seed (`occupied_seed_relative_equilibrium`), and zero derivatives of the complete rotating-frame force defect along both phase circles (`occupied_seed_full_force_zero_modes`). The individual phase tangents are nonzero and independent on that seed. `two_gapless_branch_directions_distinct` derives different angular ratios for the two finite-pitch Goldstone branches from the action-derived mixed phase row. The exact Noether action identity and both finite-pitch branches compile as imported handoffs. `occupied_classical_ward_goldstone_certificate` states these results on one seed and exact live history.

Red-team finding: `occupied_seed_ward_and_branches` bundles compatible results on the *same background* but does not prove the Goldstone spectral branches from the Ward identity alone. Their separate spectral argument remains required. The native force-path derivative is not yet formalized as a full Frechet Hessian operator identity. The periodic-box limit is not a fixed-physical-scale continuum limit, and the prepared occupied seed is not proved dynamically selected. These are claim boundaries, not silently satisfied gates.

The released proof library at 28ac6e6 had 669 nonblank, noncomment Lean lines. The local research extension adds the exact phase group law, two-parameter force-defect orbit, occupied-seed finite-phase injectivity, and additive angle coordinates. It exceeds 1,000 such lines in the current branch. The original new-project freeze and porting requirements were historical release gates, not mathematical counterexamples. The expanded project has since passed its precheck and been accepted as LeanPool PR #1823.

## Accepted registration and source parity

The accepted [LeanPool project card](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-ward-identity.yaml)
at merge `e17b20495593b6877267a3fdd9856c17959b4e30` registers
`C19Ward.full_force_two_phase_ward` as the principal declaration, with the
corresponding challenge/submission. This theorem holds for every native
lattice and vector layer and two unit complex phase factors. It combines
the proved complete chi-force covariance (local and transported responses)
with the existing matter-phase force covariance, without an equilibrium
or spectral premise.

The action-angle invariance and first angle responses are supporting
consequences of the existing pooled
`LeanNoether.substrateC19Lagrangian_phase_invariant` through
`exact_action_two_phase_handoff` and constancy along the phase orbit.
The separate Goldstone theorem remains responsible for the finite-pitch
spectral branches.

The reviewer changed the project root's imports and generated heading,
the registered exercise pair, formalization metadata and project card.
All 18 production proof modules were unchanged in that review repair.
The standalone owner source already proves the main force declaration.
The initial downstream port adapts provider imports (pooled Noether,
Gauge matter-phase and Goldstone), uses its existing affine velocity-line
name, drops an unused finite-site context variable from FinalCertificate,
and removes diagnostic checks. No review-induced mathematical backport
is required. The final reviewed head `895b9e2340e015bb8d4fcd530e8a45a0c504b0c8`
uses the direct full-force theorem in the exercise wrapper, with unchanged
theorem statement and production proof modules. LeanPool PR #1823 merged on
January 1, 2027 at `e17b20495593b6877267a3fdd9856c17959b4e30`; no physical validation
is claimed.
