# Reference-equivalence tests of two reimplementations, at software commit b042eae

`pytest_b042eae.txt` is the output of

    python -m pytest tests/test_sparse_cca_pma.py tests/test_sparse_cca_reference.py tests/test_procrustes_vegan.py -v -p no:cacheprovider -rs

run on 2026-12-29 inside a throwaway container created from the deployment image (`meta2banalyst-backend:local`) with the
commit's `backend/app` and `backend/tests` mounted read-only from a `git archive` of b042eae3723af3706fe954bcc042aa4bc48c2aae,
after `install.packages("PMA", lib = "/tmp/Rlib", repos = "https://cloud.r-project.org")` (`pma_install_b042eae.log`: PMA 1.2.4)
and with `R_LIBS_USER=/tmp/Rlib`. The image's own R is 4.4.2 with vegan 2.7-8. The deployment image does not carry PMA; PMA
joined the image's optional packages in this commit (`docker/install_r_packages.R`), so a build of the image from it installs PMA
when CRAN is reachable, and `test_sparse_cca_pma.py` skips where PMA is absent.

What the tests hold:

- `test_sparse_cca_pma.py` (5 designs): the NumPy reimplementation of PMA's `CCA` (standard type) and `PMA::CCA` called through rpy2
  with the same penalties and 200 alternating iterations give the same canonical vectors up to sign (max absolute difference below 1e-4)
  and the same composite correlations (below 1e-5).
- `test_sparse_cca_reference.py` (9): at the unpenalised limit the module equals the singular value decomposition of the standardised
  cross-covariance, component by component; the L1 bounds hold and the solution is a fixed point of the alternating update; a planted
  support is recovered where the dense solution spreads; the result states its method and validation status.
- `test_procrustes_vegan.py` (4 designs): `vegan::protest` given the module's own permutation matrix returns the same m2, the same
  Procrustes correlation and the same permutation P.

Why these tests exist: the eighth blind review (2026-12-29, R2-M5) asked for the sparse CCA exemption to be closed or surfaced. Writing
the reference test showed the previous implementation reported "canonical correlations" above 1 (1.59 on a 60-sample simulation) and a
second component that was an artefact of an unnormalised deflation; the module was rewritten as PMA's CCA (commit b042eae).

## The planted failures of the retry fix (af2b053)

`pytest_b042eae_planted_failures.txt` is the output of

    python -m pytest tests/test_repair_loop.py tests/test_covariate_resolution.py -q -p no:cacheprovider

run on 2026-12-29 in a throwaway container from the same image with the `backend/app` of b042eae (the commit before the retry fix)
mounted read-only and the `backend/tests` of af2b053 (the fix). Three of the four tests added with the fix fail there: the retry
removed the covariate `Age`, which the session holds, because the module's error had listed it among the available columns
(`test_a_covariate_the_session_holds_is_kept_when_the_error_lists_it`: the second call carries an empty list); `resolve_covariates`
dropped an absent covariate without an error (`test_resolve_covariates_matches_case_insensitively_and_refuses_what_is_absent`); and the
metabolome marker did not find the reference level `-21` the executor names for a numeric grouping column, which the executor
writes as a string (`test_marker_finds_a_reference_level_the_executor_names_as_a_string`). The fourth test
(`test_a_reference_level_the_column_holds_is_not_dropped`) passes on both trees: it guards the rule that the retry does not drop a
reference level the grouping column holds. The same tests on the tree of af2b053 pass (the full-suite record of that commit).

The live counterpart is `results/v9/retry_live.json` (planted failures through the preview and execution endpoints). Its record of
the runs at af2b053 is the one kept; the first run, at b042eae, was overwritten by the second, and its three findings are the
failures above.

## The same tests at af2b053

`pytest_af2b053.txt` is the same command on the trees of af2b053 (the parent of the release commit), in a throwaway container with
PMA installed (`pma_install_af2b053.log`): 18 passed. The two files differ from those of b042eae in nothing that the tests reach
(`sparse_cca.py` and `cross_omics.py` are byte-identical between the two commits). At the release commit 2fa30d0 the two R-dependent
test modules open with `pytest.importorskip("rpy2.robjects")`, so that the continuous-integration runner, which has no rpy2, skips
them instead of failing collection; the tests themselves are unchanged.
