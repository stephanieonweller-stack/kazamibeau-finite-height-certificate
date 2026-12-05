# Data Dictionary

## Historical authenticated CSVs
- `kazamibeau_joint_alphabet_frozen.csv`: 1,448 final parent cells and seven-state joint word.
- `kazamibeau_event_time_fold_grammar.csv`: original 176-row coarse-grid event-time grammar ledger.
- `kazamibeau_event_time_rewrite_families.csv`: original 176-row coarse-grid rewrite-family ledger.
- `kazamibeau_event_time_u_wall_barrier.csv`: original 176-event / 352-side barrier ledger.
- `kazamibeau_fold_reduced_code.csv`: 674-symbol canonical fold root.
- `kazamibeau_fold_multiplicity_factorization.csv`: 457 copy-number sites with multiplicity and excess copies.
- `kazamibeau_first_order_markov_stress_test.csv`: fitted first-order Markov null for the 1,448-symbol word.
- `kazamibeau_reduced_first_order_markov_stress_test.csv`: fitted first-order Markov null for the 674-symbol root.
- `kazamibeau_calculation_audit_2026-08-24.csv`: original 37-check historical audit.

## Historical Level-4 provenance
- `level4_full_singularity_census.json`: original 176 candidate split/merge rows from the historical finite-grid scanner.
- `level4_componentwise_events.json`: original coarse componentwise event inventory.
- `kazamibeau_level4_exact_eliminant_audit.csv`: intermediate exact test at each historical stored critical prime; 169/176 close before re-localization.
- `kazamibeau_level4_exact_eliminant_summary.json`: summary of that intermediate stored-prime audit.

## Corrected authoritative Level-4 exact census
- `kazamibeau_level4_exact_event_census_175.csv`: authoritative 175-row exact event census after six prime re-localizations and removal of historical false event 148.
- `kazamibeau_level4_exact_event_census_175_summary.json`: corrected exact totals and residual bounds.
- `kazamibeau_event_time_fold_grammar_corrected_175.csv`: corrected retained-event grammar marginals/rows.
- `kazamibeau_event_time_rewrite_families_corrected_175.csv`: corrected 122 split / 53 merge FF rewrite-family ledger.
- `kazamibeau_event_time_u_wall_barrier_corrected_175.csv`: historical-coordinate barrier ledger with false event 148 removed.
- `kazamibeau_event_time_u_wall_barrier_exact_175.csv`: freshly polished 350-side barrier ledger evaluated at the corrected exact event coordinates; authoritative for the corrected Forced-FF event census.
- `relocalized7_component_changes.json`: direct local component-count scan used to resolve the seven stored-prime residuals.

## I.110 reproducibility ledgers
- `kazamibeau_i110_u_zero_census.csv`: 2,131 polished final-freeze u=0 roots with F2 cross-evaluation and active-wall flag.
- `kazamibeau_i110_F2_zero_census.csv`: 2,896 polished final-freeze F2=0 roots with u cross-evaluation and active-wall flag.
- `kazamibeau_i110_wall_zero_pairing.csv`: 313 active-u-wall / inactive-F2-zero pairs with separation and cross-field values.

## Independent verification
- `kazamibeau_independent_reaudit_2026-08-24.csv`: independent arithmetic/cross-ledger audit of the historical ledgers; retained as pre-Level-4-correction provenance.

## Executable provenance
- `provenance/recompute_level4_corrected_175.py`: builds the corrected exact census from the recovered Level-4 data and exact field equations.
- `provenance/relocalize_level4_residuals.py`: scans intervening primes and local connected-component changes for the seven historical stored-prime residuals.

## Interval-certified Level-4 closure
- `kazamibeau_level4_interval_certificates_175.csv`: interval-Newton certificates for all 175 corrected exact one-prime folds, including certified T boxes, lambda enclosures, u bounds, F2_TT bounds, and eliminant-derivative bounds.
- `kazamibeau_level4_interval_certificates_175_summary.json`: aggregate event-fold certification status and global margins.
- `kazamibeau_event_time_u_wall_interval_certificates_350.csv`: validated interval certificates for all 350 left/right exterior u-walls, with root-isolation/monotonicity information and full-box F2 lower bounds.
- `kazamibeau_event_time_u_wall_interval_certificates_350_summary.json`: aggregate 350-wall certification result; global certified F2 lower bound 0.2184581857382026.


## I.111 DNA synthesis artifacts
- `data/kazamibeau_dna_transition_matrix_7state.csv`: all 49 ordered transitions for the seven realized joint states, with counts and row-normalized probabilities.
- `data/kazamibeau_dna_block_language_stats.csv`: observed vocabulary, absent-word count, block entropy, and conditional entropy increment for block lengths 1-8.
- `data/kazamibeau_dna_absent_bigrams.csv`: the 17 empirically absent length-2 words; empirical absence only unless separately forced by the exact fold grammar.
- `data/kazamibeau_dna_lag_mutual_information.csv`: direct lag mutual information for lags 1-50 on the 1448-symbol train.
- `data/kazamibeau_dna_arc_geometry_summary.json`: direct interval geometry check for the 1448 parent cells.
- `data/kazamibeau_dna_genealogy_summary.json`: direct summary of the portable 1448-cell genealogy closure and ladder scope.
- `data/kazamibeau_dna_genealogy_maturation_distribution.csv`: maturation-cutoff distribution for all 1448 final cells.
- `data/genealogy_1448_closed_cellwise.csv`, `genealogy_1448_ladder.csv`, `genealogy_1448_events.csv`: source genealogy artifacts copied into the archive for direct reproducibility.
