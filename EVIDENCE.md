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
https://github.com/LargoKoushal/calculator/pull/9

- Self-review: Reviewed batch-processing, tests, Dockerfile, CI workflow 

## 2. Test failure, diagnosis and fix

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

After the fix (CI success): 
dea0604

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
Job: tests
Failed step: Run the tests
Log message: "FAILED test_batch_calculator.py::test_process_calculation - NotImplementedError: Complete process_calculation for the coursework"

After fix:
Event: Pushing commit dea0604 to coursework branch
Runner: ubuntu-latest
Job: tests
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
Short transcript:
FAILED test_batch_calculator.py::test_process_calculation - assert 3.0 == 5
1 failed, 19 passed in 0.16s

Base commit:
32d6af3757f72c6862b29365ed4845dda481c059

Working tree state:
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
Short transcript:
QUALITY GATE PASSED
20 passed in 0.13s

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

- Container build/run commands and image tag:
Image tag:
Calculator:latest

Build command:
podman build -t calculator:latest .

Normal batch:
podman run --name calculator-test localhost/calculator:latest
podman cp calculator-test:/app/results.csv evidence/container-normal-results.csv
diff -u results.csv evidence/container-normal-results.csv

Mixed batch:
podman run --name calculator-mixed localhost/calculator:latest python3 batch_runner.py data/mixed.csv mixed-results.csv
podman cp calculator-mixed:/app/mixed-results.csv evidence/container-mixed-results.csv
diff -u mixed-results.csv evidence/container-mixed-results.csv

- Input/output transfer:
Input CSV files copied into the image during the build process using "COPY data ./data", the container accesses these files from /app/data/ when performing calculations.
Output CSV files generated inside the container within /app/ are retrieved using "podman cp" to copy them wherever the user might want them.

- Mixed-run interpretation:
Out of 8 calculations, there was 4 successes and 4 failures respectively. The notable part of this run is that the program didn't terminate when processing an erroneous calculation, but handled it successfully and moved on each time.
For example, tuple 3 shows a successful calculation right after a failure in tuple 2, and tuples 6 and 7 are also successfully calculated after an error in tuple 4 and 5, which demonstrates that failures are handled independently without causing a crash or termination of the program.

- Python version and Docker environment:
Python 3.12.3
pytest 9.1.1
Podman 4.9.3

## 5. Container checks in CI during development

- Checked-out source commit and CI run:
Source commit:
eae40aae419800a7fa7a5174e76e586299a9fc6d
CI run:
https://github.com/LargoKoushal/calculator/actions/runs/50292870375
Saved CI summary:
evidence/container-check-CI.pdf

- Test gate, image build and smoke-test outcomes:
The CI workflow runs ./check.sh which executes the pytest test suite. Once all the tests have passed successfully, it runs "docker build -t calculator:ci ." to build a container image using the freshly checked out repository. After building an image with explicit tag "calculator:ci", the next step was the container smoke test which creates a container from calculator:ci and runs batch_runner.py using smoke-test/input.csv to generate smoke-results.csv. This .csv file is then compared with smoke-test/expected.csv and the smoke test passes once the comparison passes with no differences.

- Smoke fixture and expected-output check:
smoke-test has two files, input.csv and smoke-expected.csv. input.csv contains three tests, and with one result being a division by zero error. The container processes input.csv then generates smoke-results.csv. The results in this file are then compared with smoke-test/expected.csv using "diff -u --strip-trailing-cr smoke-test/expected.csv smoke-results.csv".

- Failure handling: 
The workflow follows each step sequentially, so if ./check.sh fails, the workflow is terminated immediately and the commit/push gets failed before the container image gets built. If the image build failed, the smoke test can't proceed. If smoke-results.csv doesn't match smoke-test/expected.csv, the smoke test returns a non zero exit code which causes CI to report a failure.

## 6. Reproduction notes

- Checkout tested during development:


- Documented setup and commands tried: [README reference]

- Outcome and any limitations:
Successfully ran the test suite and native batch-processing commands. Built and ran the container locally using Podman, and verified its output against the expected results. The CI workflow also successfully built the image and passed the container smoke test.

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
