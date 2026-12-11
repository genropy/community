# community

The Genropy community platform, base project: the `comm` package and a minimal instance.
The production deployment — all optional packages, Docker build — lives in a separate,
private repository.

## Forge — GitHub

- **Repository**: https://github.com/genropy/community — **public**.
- **CLI**: `gh`. This repository stayed on GitHub when the Softwell organization moved to
  `hub.genro.com` in October 2026: the whole `genropy` org is public and is not moving.
- **No issue templates** here. Keep issues short: a few lines on the problem, no
  investigation logs.

## Maintainer

**Davide Paci** (`davide.paci@softwell.it`, GitHub `dgpaci`) — owns the repository and
reviews its pull requests. A pull request is assigned to its author, who merges it after
the review.

## Target branch for pull requests

**`master`**, which is also the repository default on GitHub (check with
`git ls-remote --symref origin HEAD`).

`origin/main` still exists and is not a working branch: it is what the branch unification
of October 2026 (`1bec490`) left behind, and as of 2026-12-11 it points at the same commit
as `master`. Never use it as a base or a target.

The README still describes a single `main` branch and pull requests against `main`: it is
out of date on this point and should be corrected.

## Language

**English** for issues, pull requests, review comments, code comments, docstrings and
repository documentation — this file included, because the repository is public and read
outside Softwell. Identifiers and commit messages are English everywhere.

Never add Claude as author or co-author: no `Co-Authored-By` trailer and no "Generated
with Claude Code" line, in commits or in pull request bodies.

## Tests and CI

`.github/workflows/python-tests.yml` runs `flake8` (`E9,F63,F7,F82`) on Python 3.8 to 3.12
at every push, and it has to pass before a pull request is opened. There is no test suite
in the repository today: when a change would warrant one, ask the maintainer before
writing it.

## Layout and dependencies

- `packages/comm/` — the community package: model, webpages, resources.
- `instances/community/` — the minimal instance: `gnrcore:adm`, `sys`, `email`, `flib`,
  `biz`, plus `comm`. Nothing else.

The optional packages the README lists (`wpn`, `srvy`, `genrobot`, `social`, `video`,
`dem`, `blog`, `oidc`, `github`, `sbs`) belong to the deployment instance, not to this
one: do not add them to `instances/community/config/instanceconfig.xml`.

## WordPress is gone — do not bring it back

Blog content belongs to the `blog` package of gnrcommunication (schema `blog`), which
knows nothing about where the posts are published. The `wordpress` package was removed
from the deployment instance, and www.genropy.org is now a Hugo site that no longer
exposes the WordPress REST API.

The historical content is already imported: `blog.blog_post` holds the posts from 2019 to
2026, each carrying its original `external_id` and `external_url`. Issue #5 asked to
configure the `wordpress` package here, and was closed as obsolete on 2026-12-11.
