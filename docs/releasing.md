# Releasing raivana to PyPI

Releases are published by `.github/workflows/release.yml` through **PyPI Trusted Publishing** (OIDC). No PyPI API
token exists anywhere: PyPI trusts a short-lived token that GitHub mints for that one workflow run. Each file is
uploaded with a signed **digital attestation** (PEP 740), shown on PyPI next to the file.

## One-time setup (3 steps, maintainer)

1. **Create a pending publisher on PyPI.** Sign in at https://pypi.org, open *Your account > Publishing*
   (https://pypi.org/manage/account/publishing/), and under *Add a new pending publisher > GitHub* enter:
   - PyPI Project Name: `raivana`
   - Owner: `michaelcgood`
   - Repository name: `raivana`
   - Workflow name: `release.yml`
   - Environment name: `pypi`

   (Once the project exists on PyPI, the same form is under *Manage project > Publishing*.)
2. **Create the GitHub environments.** In the repository, open *Settings > Environments*. Create `pypi`, and under
   *Deployment protection rules* add yourself as a required reviewer, so each release waits for a click. Optionally,
   create `testpypi` and repeat step 1 on https://test.pypi.org with environment `testpypi`.
3. **Release by tag.** Set the same version in `pyproject.toml` and `src/raivana/__init__.py`, commit, then
   `git tag vX.Y.Z && git push origin vX.Y.Z`. The workflow checks that the tag equals the package version, builds
   the sdist and wheel, runs `twine check --strict`, fails if any non-first-party file would ship, smoke-tests the
   wheel offline with no API key, then waits for your approval in the `pypi` environment before uploading.

A manual run (*Actions > Release to PyPI > Run workflow*) publishes to TestPyPI by default. That is a dry run of the
whole path.

## After the first release

`uvx raivana scan` works for anyone with uv installed: uv downloads the wheel into a cached environment and runs it.
Only the four core dependencies (pydantic, pyyaml, click, rich) are installed. No API key and no setup are needed.
