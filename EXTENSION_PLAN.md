# Two-phase Ward extension

Finish line: at least 1,000 substantive Lean source lines, guarded Lean 4.37.0 build and complete owner axiom audit. Keep the exact V3.7 action and pinned Noether/Goldstone providers unchanged. Work only on the local research branch; the published preprint/release remains intact.

Closest owner declarations at released main 28ac6e6: `full_force_two_phase_ward`, `relative_equilibrium_two_phase_orbit`, `relativeDefect_zero`, `occupied_seed_relative_equilibrium`, `occupied_seed_full_force_zero_modes`, `occupied_seed_phase_independence`, and `occupied_classical_ward_goldstone_certificate`. C19Core provides `rotatePsi`; Goldstone provides the occupied seed and finite-pitch branches. The new implications are the exact two-phase group action, full force-response identities over the two-parameter orbit, and a free two-phase action on the occupied seed (no hidden stabilizer).

Pass gates: check the provider declarations and compile their use, prove exact composition/identity/inverse on both native fields, derive the two-parameter force defect from the existing exact equilibrium theorem, prove full vector directional response, establish distinct phase parameters on the occupied seed, run full owner build/axiom/declaration audit and count qualifying lines.

Disallowed mechanisms: alter action, insert phase response into the force, assume equilibrium instead of deriving it for the occupied seed, turn classical phase directions into quantum particles, or infer the imported spectral branches solely from Ward covariance.

Claim boundary: classical finite-lattice global U(1)×U(1) force symmetry and occupied orbit geometry. No full Fréchet Hessian, generic-background selection, nonlinear stability, fixed-measured-scale continuum, or physical gauge charge is claimed.

Discovery: `c19.py before` failed on an unrelated missing registered LeanHiggsSelfCouplingDerivation checkout. This is a provider coverage gap. Closest pinned local declarations were inspected and compiled `#check`/application is required. No absence claim follows from the scan failure.
