# RootCause AI - Demo Repository

A tiny Python project whose CI you **break on purpose**, so that RootCause AI
has real GitHub Actions failures to investigate.

## 1. Publish it as its own public repo

This folder is a **template** inside the RootCause AI repo. Copy it to its own
folder next to the app, so the two Git repos are kept separate (Windows `cmd`, run from the app folder):

```cmd
xcopy demo_repo ..\rootcause-ai-demo\ /E /I /H
cd ..\rootcause-ai-demo
git init -b main
git config user.name "<Your Name>"
git config user.email "<id>+<your-user>@users.noreply.github.com"
git add .
git commit -m "Healthy demo project"
git remote add origin https://github.com/<your-user>/rootcause-ai-demo.git
git push -u origin main
```

- Create the **empty** public repo `rootcause-ai-demo` on github.com first (no README, no .gitignore, no license).
- The no-reply email keeps your real address off public commits. Find yours at https://github.com/settings/emails.

Open the **Actions** tab: the **Python CI** run should be green ✅.

## 2. Failure scenarios

Apply ONE scenario, commit, push, and watch the run fail ❌.
Then open RootCause AI, enter `<your-user>/rootcause-ai-demo`, and click **Investigate**.

### Scenario 1 - Missing dependency (`ModuleNotFoundError`)
Add this as the first line of `calculator.py` (but do NOT add it to `requirements.txt`):

```python
import requests  # noqa: F401
```
```cmd
git commit -am "Use requests in calculator" && git push
```
**Expected diagnosis:** `dependency` - *No module named 'requests'* → add `requests` to `requirements.txt`.

### Scenario 2 - Failing unit test (`AssertionError`)
Introduce a bug in `calculator.py`:

```python
def add(a: float, b: float) -> float:
    return a - b   # bug!
```
```cmd
git commit -am "Refactor add()" && git push
```
**Expected diagnosis:** `test_failure` - *FAILED tests/test_calculator.py::test_add*.

### Scenario 3 - Bad dependency pin (`No matching distribution found`)
Change `requirements.txt` to a version that doesn't exist:

```text
pytest==99.0.0
```
```cmd
git commit -am "Pin pytest" && git push
```
**Expected diagnosis:** `dependency` - *No matching distribution found for pytest==99.0.0*.

## 3. Reset to healthy

```cmd
git revert HEAD --no-edit && git push
```

Each scenario + revert gives you more history - useful later for the
RAG knowledge base (Phase 3) and the failure-risk ML model (Phase 5).