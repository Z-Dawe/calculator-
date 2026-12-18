# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: 213e4d2aa50a02580c0c28ce9ba87efd1bdc0cd3
- Reused lab files, tests and examples: The original calculator.py and existing lab documentation.
- Feature branch and PR: coursework-batch
- Self-review: Two very concrete things that need checking are that the batch code calls are the original arithmatic functions and the CI Docker Steps follow after the test steps.

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: test_batch_calculator.py::test_batch_add. 
- Expected result and actual failure: The tesst expects ("OK", 8, "") when adding 5 and 3 the function managed to raise NotImplementedError so it failed one test and passed the other 4 tests
- Before/fix commits: Failing workflow commit: 9526169 Fixed Workflow Commit: e618d9d https://github.com/Z-Dawe/calculator-/commit/9526169b49f578c625c2c96ccd840a1721ce8181, https://github.com/Z-Dawe/calculator-/commit/e618d9dfab9da7388da2513914f1f171c890dc0
- Failing/passing local runs: The failure is in evidence/local-failure.txt. After the fix .venv/bin/python -m pytest -q reported the five passes it needed.
- Failing/passing CI runs: The failure was saved in evidence/ci-failure.pdf and eidence/cifailure.txt. 
Fail run 1: https://github.com/Z-Dawe/calculator-/actions/runs/48644743976
Passing run 3: https://github.com/Z-Dawe/calculator-/actions/runs/50298742862
- CI diagnosis: The run any checks step failed since pytest reached process calculation and hit the error "NotImplementedError".
- Cause and implementation fix: The Batch function was a stub. The fix trims the inputs and validates the operation and numbers and checks for division by zero and then calls the closest lab function similar to it.

## 3. Repeatable checks and local hook

- Common check script: scripts/check.sh runs pytest from the repsitory root. Github Actions calls it with ./script/check.sh. https://github.com/Z-Dawe/calculator-/blob/22e8c7d0a76605554cd0a3204c1b855b632391de/scripts/check.sh
- Prerequisites and hook installation: Python and pytest are required. 
- Blocked commit attempt: evidence/hooked-blocked.txt shows the hook starting pytestm collecting five tests and failing on test_batch_add. The other four tests passed.
- Permitted commit after the fix: The calculator fix was commited as e618d9dfab9da7388da2513914f1f171c890dc0e. The saved evidence helps me to establish that the commit exists and its CI run passed. It shouldnt include any terminal transcript of the successful local hook execution.
- Hook limitations and independent CI checks: Git hooks installed in .git/hooks/ are local to one checkout. A new clone needs its own hook installaion. Github actions checks the pushed commit independently  so it can catch any failure een when a developer has no local hook installed.

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: The normal batch made six successes and zero errors. The mixed batch produced four succecsses and four errors. The output CSV's and mixed run diagnotistics are saved under evidence/ .
- Container build/run commands and image tag: The image tag was coursework-calculator with /app as the working directory. 
Build command: docker build -t coursework-calculator .
run command docker run --rm --mount "type=bind,source=$PWD/data,target=/input,readonly" --mount "type=bind,source=$PWD/evidence,target=/output" coursework-calculator/input/mixed.csv /output/docker-mixed-result.csv
https://github.com/Z-Dawe/calculator-/blob/22e8c7d0a76605554cd0a3204c1b855b632391de/Dockerfile
- Input/output transfer: The container read mixed.csv through the read only /input mount. It read through the result /output, which then placed docker-mixed-result.csv in the Mac's evidence/ folder.
- Mixed-run interpretation: Recird 2 res=tyrbed "DIVISION_BY_ZERO. Processing continued and record 3 managed to succeed with 20.0. diff -u evidence/mixed-results.csv evidence/docker-mixed-results.csv found no differences.
- Python version and Docker environment: The mac virtual enviroment reported python 3.12.16. The Docker CLI reported 2910.2 build 57d3ebd. The container also used python:3.12-slim on Docker desktop on the Apple silicon Mac.

## 5. Container checks in CI during development

- Checked-out source commit and CI run: 22e8c7d0a76605554cd0a3204c1b855b632391de The saved evidence is evidence/CI Docker Pass.pdf.
Commit: https://github.com/Z-Dawe/calculator-/commit/22e8c7d0a76605554cd0a3204c1b855b632391de
Passing Docker job: https://github.com/Z-Dawe/calculator-/actions/runs/50310661147/job/155187771056
- Test gate, image build and smoke-test outcomes: runs any checks, build docker image and run docket smoke test all passed in that exact order. 
- Smoke fixture and expected-output check: The container processed data/mixed.csv and wrote a new CSVin the CI runners temporary directory. diff -u compared it with the commited native output in evidence/mixedresult.csv. The files lso matched.
- Failure handling: A failed python test stops the later docker steps. If the container runs ok but writes the different CSV content, diff will return a non zero exit status and fail the smoke test.

## 6. Reproduction notes

- Checkout tested during development: A new temporary clone of coursework-batch was tested at 22e8c7d0a76605554cd0a3204c1b855b632391de. The clone used the commited source and existing mac python enviroment.
- Documented setup and commands tried: The reproduction check ran ./scripts/check.sh, processed data/normal.csv and data/mixed.csv with python3 batch_runner.py and then compared both the generated files against there commited native outputs using duff -u. The readme at this commit then tells me about the interactive calcaulator and the coursework extention but lacks the full release and batch commands required by R12
https://github.com/Z-Dawe/calculator-/blob/22e8c7d0a76605554cd0a3204c1b855b632391de/README.md
- Outcome and any limitations: All five of the tests passed in the fresh source checkout. The normal run produced six successes and zero errors. The mixed run also produced four successes and four errors. Both CSVs matched their commited outputs. This check reused installed dependencies and did not rebuild the container. The final tagged release and its fresh checkout are still things that are outstanding currently.

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
