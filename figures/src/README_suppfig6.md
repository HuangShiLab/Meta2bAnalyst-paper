# Supplementary Figure 6: the plan-review interface (a screen capture)

`suppfig6_capture.spec.ts` is a Playwright script, not part of the software repository's suite. It signs in to a
stack built from the paper's software commit **without a language-model key** (project `meta2banalyst-nokey`,
`http://localhost:8180`; the classroom account `student01`), loads the bundled Multi-omics demo dataset on the
Agent page, uploads the PDF of a paper the platform holds a saved plan for (`papers/oral_multiomics_2025.pdf`,
Shibl 2025), waits for the plan card, and saves a clip from the card's first line to its Confirm button at a
viewport of 1,200 by 3,400 pixels. The capture is then cropped by `crop_suppfig6.py` (`python3 figures/src/crop_suppfig6.py /tmp/plan_card.png`):
36 pixels at the top and 44 at the bottom (the previous message's edge and the timestamp) are removed and the
result saved as `figures/submission/SupplementaryFig6_plan_card.{png,tiff}` at 300 dpi. Nothing in the content is
changed. The capture was taken at software commit 1bb3a27 on 2026-12-29 (the stack must have room under the
account's storage quota: the acceptance harness leaves its sessions behind, and a full quota fails the demo
upload with HTTP 413).

To repeat it, copy the spec into the software repository's `frontend/e2e/` under any `zz_*.spec.ts` name and run

    E2E_BASE_URL=http://localhost:8180 CAPTURE_OUT=/tmp/plan_card.png npx playwright test e2e/zz_capture_card.spec.ts --workers=1

then remove the copy and restore `frontend/test-results/.last-run.json` (`git checkout -- frontend/test-results/.last-run.json`).
Never run it against the development stack: that stack has a language-model key, and the saved-plan path would not be taken.
