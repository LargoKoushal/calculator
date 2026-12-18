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

- Starting commit: 

  20a0e6af4ef136a1cef210cb9e6ce788462b38c9

- Reused lab files, tests and examples:

  calculator.py
  test_calc.py
  README.md
  requirements.md
  requirements-dev.txt
  check.sh
  Dockerfile
  .github/workflows/
  .gitignore

- Feature branch and PR: [name, URL and saved PR file in evidence/]

  coursework

- Self-review: [what you checked in the diff and the outcome]

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test:

R1, test_process_calculation() in test_batch_calculator.py

- Expected result and actual failure:

  The asserted result was ("OK", 3, "") but the function raised a NotImplementedError

- Before/fix commits:
  
  Before the fix (CI failure on commit push): 97c7f10
  Names of evidence files stored in evidence/: 
  
  local-before.txt
  CI_failure_before_fix.png
  CI_workflow_results_before_fix.png
  
  After the fix (CI success): dea0604
  Names of evidence files stored in evidence/: 
  
  CI_success_after.png
  local-after.txt

- Failing/passing local runs: 

Before fix:
Command: python3 -m pytest -v > evidence/local-before.txt 2>&1
Outcome: 1 failed, 5 passed in 0.13s

After fix:
Command: python3 -m pytest -v > evidence/local-after.txt 2>&1
Outcome: 6 passed in 0.10s

- Failing/passing CI runs: [URLs, matching commit hashes and saved files in evidence/]

Before fix:

Commit: 97c7f1088075eca22d53e20ed1ab100990a03437
CI run: https://github.com/LargoKoushal/calculator/actions/runs/50107245038
Result: Failed
Evidence: 
evidence/CI_failure_before_fix.png
evidence/CI_workflow_results_before_fix.png

After fix:

Commit: dea06049739a77f47ec3ac9e63458aa04997a18a
CI run: https://github.com/LargoKoushal/calculator/actions/runs/50127651693
Result: Passed
Evidence:
evidence/CI_success_after.png

- CI diagnosis:

Before fix:
Event: Pushing commit 97c7f10 to coursework branch
Runner: ubuntu-latest
job: tests
Failed step: Run the tests
Log message: "FAILED test_batch_calculator.py::test_process_calculation - NotImplementedError: Complete process_calculation for the coursework"

After fix:
Event: Pushing commit dea0604 to coursework branch
Runner: ubuntu-latest
job: tests
Outcome: All steps passed successfully (Run the tests exited with code 0)

- Cause and implementation fix:

The failure occurred because process_calculation wasn't written yet, having a placeholder that raised NotImplementedError instead of outputting the expected tuple.
This was fixed by replacing the contents of process_calculation() with code that handled the inputs and any errors in the order of their priority.

## 3. Repeatable checks and local hook

- Common check script:

Path: check.sh
Local and CI invocation: ./check.sh

- Prerequisites and hook installation:

python 3.12.3
pytest 9.1.1

cp hooks/pre-commit .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
chmod +x check.sh

- Blocked commit attempt:

short transcript:
FAILED test_batch_calculator.py::test_process_calculation - assert 3.0 == 5

base commit:
32d6af3757f72c6862b29365ed4845dda481c059

working tree state:
On branch coursework
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   test_batch_calculator.py

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	.Rhistory
	SUBMISSION.template.txt
	watch_deployment.py

- Permitted commit after the fix:

short transcript:
QUALITY GATE PASSED

resulting hash:
ff01dc12c7bded6c43e08ef2d34cbb0949168b70

- Hook limitations and independent CI checks:

Hooks are not automatically copied over when someone clones a repository, and they can be disabled or bypassed anyway.

## 4. Native and container batch runs

- Native normal/mixed runs:

python3 batch_runner.py data/normal.csv results.csv
cp results.csv evidence/results.csv
python3 batch_runner.py data/mixed.csv mixed-results.csv > evidence/summary.txt 2> evidence/errors.txt
cp mixed-results.csv evidence/mixed-results.csv

- Container build/run commands and image tag: [README reference or commands]
- Input/output transfer: [how files enter and leave the container]
- Mixed-run interpretation: [summary, one error and later successful records]
- Python version and Docker environment:

Python 3.12.3
pytest 9.1.1
Podman 4.9.3

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
