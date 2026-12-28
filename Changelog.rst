Changelog
=========

.. towncrier release notes start

actions-reuse 5.12.7 (2026-12-28)
=================================

No significant changes.


actions-reuse 5.12.6 (2026-12-21)
=================================

No significant changes.


actions-reuse 5.12.5 (2026-12-15)
=================================

No significant changes.


actions-reuse 5.12.4 (2026-12-07)
=================================

No significant changes.


actions-reuse 5.12.3 (2026-11-30)
=================================

No significant changes.


actions-reuse 5.12.2 (2026-11-23)
=================================

No significant changes.


actions-reuse 5.12.1 (2026-11-16)
=================================

Bugfixes
--------

- Auto-merge minor and patch dependabot pre-commit updates in ``shared-automerge`` when the commit headline has a conventional-commit prefix such as ``build(deps):``, or when the ``Bumps`` line carries on with a sentence after the versions. (`#421 <https://github.com/fizyk/actions-reuse/issues/421>`__)


actions-reuse 5.12.0 (2026-11-09)
=================================

Features
--------

- - Add an ``apt-install`` composite action, and an ``apt-packages`` input to ``shared-tests-pytests`` using it to install system packages before the tests on Linux runners. (`#414 <https://github.com/fizyk/actions-reuse/issues/414>`__)


actions-reuse 5.11.1 (2026-11-02)
=================================

No significant changes.


actions-reuse 5.11.0 (2026-10-26)
=================================

Features
--------

- Auto-merge dependabot requirement range updates in ``shared-automerge`` unless they permit a new major version.


Bugfixes
--------

- Move mermaid-render's npm lockfile to the repository root and update it with dependabot again, which can open npm pull requests, security updates included, outside ``.github``.
- Skip ``towncrier check`` in ``shared-pr-check`` based on who opened the pull request rather than on the actor of the run, so pull requests opened by ``dependabot[bot]``, ``pre-commit-ci[bot]`` or ``renovate[bot]`` that get extra commits from ``github-actions[bot]`` (like rendered diagrams) no longer fail, while all other pull requests always need a newsfragment, even after a bot pushes to them.


Misc
----

- `#378 <https://github.com/fizyk/actions-reuse/issues/378>`__


actions-reuse 5.10.3 (2026-10-19)
=================================

Bugfixes
--------

- Update mermaid-render's mermaid-cli with renovate, as dependabot cannot open pull requests changing npm files under ``.github``. (`#387 <https://github.com/fizyk/actions-reuse/issues/387>`__)
- Read dependabot versions from the commit body in ``shared-automerge`` when the commit headline was shortened, so pre-commit hook updates get auto-merged.


actions-reuse 5.10.2 (2026-10-12)
=================================

Bugfixes
--------

- Skip renovate pull requests in ``shared-pr-check``.


actions-reuse 5.10.1 (2026-10-05)
=================================

Bugfixes
--------

- Arm auto-merge on dependabot pull requests only when the commit records a ``semver-minor`` or ``semver-patch`` update type. Security updates carry no ``update-type``, so major bumps fixing an advisory slipped past the major-version check and were merged; those now fall back to the versions in the commit headline and are armed only for a single dependency whose major version (and minor version, before 1.0) stays the same. (`#377 <https://github.com/fizyk/actions-reuse/issues/377>`__)


actions-reuse 5.10.0 (2026-09-28)
=================================

Features
--------

- Arm auto-merge on non-major renovate pull requests in ``shared-automerge``. The calling repository's renovate config has to add ``"commitBody": "Update-Type: {{updateType}}"``, since that is what the update type is read from. (`#358 <https://github.com/fizyk/actions-reuse/issues/358>`__)


Bugfixes
--------

- Grant the shared-automerge app token ``workflows: write``, so auto-merge no longer gets disabled with ``workflow_policy_update_error`` when a pull request changing ``.github/workflows/`` is behind its base branch (e.g. the second of two dependabot GitHub Actions bumps). The GitHub App installation must grant the Workflows permission, or minting the token fails. (`#372 <https://github.com/fizyk/actions-reuse/issues/372>`__)


Misc
----

- `#358 <https://github.com/fizyk/actions-reuse/issues/358>`__, `#371 <https://github.com/fizyk/actions-reuse/issues/371>`__


actions-reuse 5.9.0 (2026-09-21)
================================

Features
--------

- Updated default Python versions:

  * Window one to 3.11 - 3.15
  * Single one from 3.14 to 3.15 (`#347 <https://github.com/fizyk/actions-reuse/issues/347>`__)


Misc
----

- `#338 <https://github.com/fizyk/actions-reuse/issues/338>`__, `#366 <https://github.com/fizyk/actions-reuse/issues/366>`__


actions-reuse 5.8.0 (2026-09-14)
================================

Features
--------

- Render mermaid diagrams with a lockfile-pinned mermaid-cli, through the new ``mermaid-render`` composite action. (`#323 <https://github.com/fizyk/actions-reuse/issues/323>`__)
- Replace pre-commit with prek as pre-commit runner (`#356 <https://github.com/fizyk/actions-reuse/issues/356>`__)
- Install pinned versions through the new ``uv-pip`` composite action, which calls ``uv pip install`` directly. ``uv-run`` with a ``pip install`` command installed into whichever interpreter owned the ``pip`` on ``PATH``, since uv seeds no ``pip`` into the environments it creates.


Misc
----

- `#356 <https://github.com/fizyk/actions-reuse/issues/356>`__


actions-reuse 5.7.0 (2026-09-07)
================================

Features
--------

- Use local action references for shared workflows and actions in this repository. (`#348 <https://github.com/fizyk/actions-reuse/issues/348>`__)


Misc
----

- `#343 <https://github.com/fizyk/actions-reuse/issues/343>`__, `#348 <https://github.com/fizyk/actions-reuse/issues/348>`__, `#351 <https://github.com/fizyk/actions-reuse/issues/351>`__


actions-reuse 5.6.0 (2026-08-24)
================================

Features
--------

- Add ``uv-pytest-coverage`` and ``pipenv-pytest-coverage`` actions, and
  ``coverage-run-mode`` on the ``tests-pytests`` workflow, running pytest under
  ``coverage run`` so a plugin under test gets the lines it imports at startup
  measured - which ``pytest --cov`` misses.


Bugfixes
--------

- Stop globbing ``<data-file>*`` into ``coverage combine`` in
  ``coverage-combine-export`` and ``coverage-combine-export-uv``, where it also
  matched ``.coveragerc`` and other runs' data files. Runs without ``parallel``
  enabled now fail there instead of reporting partial data.


Misc
----

- `#314 <https://github.com/fizyk/actions-reuse/issues/314>`__, `#334 <https://github.com/fizyk/actions-reuse/issues/334>`__


actions-reuse 5.5.0 (2026-08-17)
================================

Features
--------

- Audit the workflows and composite actions with `zizmor <https://docs.zizmor.sh/>`__ on every pre-commit run.
  Its ``unpinned-uses`` policy allows tag references into ``fizyk/actions-reuse`` itself - a hash pin cannot name the commit that carries it - and requires a hash everywhere else; every other suppression sits inline next to the code it excuses. (`#313 <https://github.com/fizyk/actions-reuse/issues/313>`__)
- Mint ``shared-release``'s app token with just *Contents: write*, *Workflows: write* and *Metadata: read* instead of the whole installation's permissions, and declare ``permissions`` on the workflows in this repository.
  The release caller only needs ``contents: read`` now, as the bump commit and the tag have always been pushed with the app token; the documented snippet was updated accordingly.
  Inputs that name a path, a Python version or a step output reach their shell through the environment rather than through template expansion; the ``command`` and install-option inputs stay expanded, as callers rely on shell syntax inside them.
  ``shared-release`` now refuses a ``version`` that is not one (``[0-9A-Za-z.+-]``) before minting the app token, as that input reaches tbump through a shell command.


Deprecations and Removals
-------------------------

- Drop the ``pipenv install --editable .`` step and the inputs that drove it: ``editable`` on the ``pipenv`` and ``pipenv-setup`` actions, ``install_editable`` on ``shared-tests-pytests``.
  A Pipfile says the same thing by itself - ``<project> = {path = ".", editable = true}`` under ``[packages]`` - so the input only duplicated it.
  Callers still passing it have to drop the line: a reusable workflow rejects an input it does not declare.


Misc
----

- `#330 <https://github.com/fizyk/actions-reuse/issues/330>`__


actions-reuse 5.4.1 (2026-08-13)
================================

No significant changes.


actions-reuse 5.4.0 (2026-08-13)
================================

Features
--------

- Move ``shared-release-schedule``'s version planning into the new ``release-plan`` composite action, which asks towncrier what a newsfragment is instead of imitating it with globs.
  The fragments directory and the fragment types come from the repository's own towncrier configuration, and every name towncrier accepts counts - custom types, sections, markdown, the counter form and extension-less fragments alike. (`#316 <https://github.com/fizyk/actions-reuse/issues/316>`__)
- Make ``shared-release-schedule`` bump levels configurable through ``minor-fragments`` and ``major-fragments``, both taking their previous behaviour as defaults.
  Previously only ``feature`` raised the minor and nothing raised the major, so a ``break`` fragment released as a patch. On a pre-1.0 project list the breaking type under ``minor-fragments`` and leave ``major-fragments`` empty.
- Support triggering ``shared-automerge`` on ``pull_request_target``, which is now the preferred trigger.
  Arming auto-merge is a one-shot action, so the ``workflow_run``/``check_suite`` triggers ran the job once per finished check to do work only needed once; they remain supported.
  ``pull_request`` is not supported, since dependabot-triggered ``pull_request`` runs get no repository secrets and cannot mint the app token.


Bugfixes
--------

- Arm GitHub's native auto-merge in ``shared-automerge`` instead of merging immediately.
  The previous approach still lost a race against external checks reporting through the Statuses API, such as pre-commit.ci: those land after the last ``workflow_run``/``check_suite`` event fires, so the merge was rejected for a pending required check and nothing re-triggered the workflow.
  This drops the ``ridedott/merge-me-action`` dependency; the author and version-bump gates it provided are kept, now read from the update metadata dependabot writes into the commit message rather than parsed out of the pull request title, as is its behaviour of approving pull requests that have no approving review yet.
- Bump ``astral-sh/setup-uv`` to 10.0.0, which no longer prunes the cache by default.
  Dependabot had never updated it in ``uv-setup`` and ``uv-build``: ``directory: "/"`` reaches the workflows but not ``.github/actions``, so the pins there are now watched explicitly.
- Fix ``shared-release-schedule`` failing for every caller outside this repository.
  It reached ``shared-release`` through the ``./.github/workflows`` shorthand, which GitHub resolves against the calling repository - none of which hold a ``shared-release.yml``. Only this repository's own caller exercised that path, where the shorthand does resolve, which kept the breakage hidden.


Deprecations and Removals
-------------------------

- ``shared-automerge`` now requires ``allow_auto_merge`` to be enabled on the calling repository.
  Callers that take this version without enabling it fail with "Auto-merge is not allowed for this repository".
  Enable it with ``gh api -X PATCH repos/OWNER/REPO -F allow_auto_merge=true``.


actions-reuse 5.3.2 (2026-08-10)
================================

No significant changes.


actions-reuse 5.3.1 (2026-08-01)
================================

No significant changes.


actions-reuse 5.3.0 (2026-07-27)
================================

Features
--------

- Add ``newsfragments-required`` input to ``shared-release-schedule``: when ``true``, release only if a newsfragment is present. Defaults to ``false``.


Improved Documentation
----------------------

- Document the ``release-schedule`` workflow in the README.


actions-reuse 5.2.8 (2026-07-20)
================================

No significant changes.


actions-reuse 5.2.7 (2026-07-13)
================================

No significant changes.


actions-reuse 5.2.6 (2026-07-06)
================================

No significant changes.


actions-reuse 5.2.5 (2026-06-29)
================================

Bugfixes
--------

- Trigger automerge on ``check_suite`` completion in addition to ``workflow_run``, so the merge is no longer raced by external checks such as pre-commit.ci that finish after the in-repo workflows


actions-reuse 5.2.4 (2026-06-22)
================================

Bugfixes
--------

- Fix `coverage-combine-export-uv` action internal references


actions-reuse 5.2.3 (2026-06-21)
================================

Bugfixes
--------

- Add missing `coverage-combine-export-uv` composite action to combine coverage files and export an XML report using uv.


actions-reuse 5.2.2 (2026-06-12)
================================

Bugfixes
--------

- Strictly define which permission is automerge given


actions-reuse 5.2.1 (2026-06-08)
================================

Bugfixes
--------

- Secure all non-release checkouts by setting `persist-credentials: false`. (`#290 <https://github.com/fizyk/actions-reuse/issues/290>`__)


actions-reuse 5.2.0 (2026-06-01)
================================

Features
--------

- Add ``shared-release-schedule`` reusable workflow: on a cron, compares ``HEAD`` against the most recent tag and triggers ``shared-release`` with the next patch version when commits exist. If any ``newsfragments/*.feature.rst`` fragments are present at the time of run, bumps the minor instead. Local ``release-schedule.yml`` runs monthly (first of the month, 06:00 UTC).


Bugfixes
--------

- Pin all GitHub Actions references to commit SHAs (supply-chain hardening) (`#288 <https://github.com/fizyk/actions-reuse/issues/288>`__)
- Replaced deprecated `tibdex/github-app-token` usage with `actions/create-github-app-token`. (`#291 <https://github.com/fizyk/actions-reuse/issues/291>`__)


actions-reuse 5.1.2 (2026-05-22)
================================

Bugfixes
--------

- Drop the ``allow-prereleases`` input from the ``uv`` and ``uv-setup`` actions
  (and from ``shared-tests-pytests``/``shared-pr-check``/``shared-release`` callsites):
  uv has no CLI flag to forbid pre-release fallback, so the input was non-functional.
  uv selects a pre-release only when no matching stable Python is available.
- uv track: install Python explicitly via ``uv python install`` rather than relying on the
  implicit download triggered by ``uv sync``.


actions-reuse 5.1.1 (2026-05-22)
================================

Misc
----

- Update all astral-sh/setup-uv to 8.1.0


actions-reuse 5.1.0 (2026-05-22)
================================

Features
--------

- Add uv build path to the ``shared-pypi`` workflow: new ``python-build`` and ``uv-build`` composite actions, and a ``dependency-manager`` input on ``shared-pypi.yml`` (``build`` default; ``uv`` opts into ``uv build`` + ``uvx twine check``).


actions-reuse 5.0.0 (2026-05-18)
================================

Features
--------

- Add uv support: new ``uv-setup``, ``uv-run``, and ``uv`` composite actions, and a ``dependency-manager`` input for ``shared-tests-pytests`` and ``shared-pr-check`` workflows.
  Migrate repository tooling from pipenv to uv.


Deprecations and Removals
-------------------------

- Remove ``requirements`` input and pip dependency manager path from ``shared-tests-pytests`` workflow.
  Projects using ``requirements:`` should migrate to uv (``dependency-manager: uv``) or pipenv.


4.4.7 (2026-04-20)
==================

Misc
----

- Make ``[skip ci]`` optional in ``shared-diagram.yml`` via a new ``skip_ci`` workflow input (default: ``false``).


4.4.6 (2026-04-13)
==================

Misc
----

- Update actions/create-github-app-token and replace deprecated field.


4.4.5 (2026-03-23)
==================

No significant changes.


4.4.4 (2026-03-21)
==================

Misc
----

- Update actions/cache and actions/upload-artifact


4.4.3 (2026-03-04)
==================

Bugfixes
--------

- Update references in new coverage-combine-export composite actions and made them auto-updateable


4.4.2 (2026-03-04)
==================

Features
--------

- Add `ACTIONS.rst` with documentation for all repository composite actions, and link it from `README.rst`.


4.4.1 (2026-02-25)
==================

Bugfixes
--------

- Editable mode installed along with `--dev` flag (2nd time) which caused side effects (as installing actually releases package).

  Now, the second pipenv install just runs `--editable .`


4.4.0 (2026-02-16)
==================

Features
--------

- Ability to install tested package as editable


4.3.0 (2026-02-05)
==================

Features
--------

- Add shared workflow to generate svg files out of mmd diagrams.


4.2.1 (2026-01-12)
==================

Misc
----

- Fix release branch reference and tbump configuration


4.2.0 (2026-01-12)
==================

Features
--------

- Add manual release workflow to this repository
- Drop python 3.9 from default python versions and add python 3.14

  Move the single defaults from 3.13 to 3.14.
- Implement shared release workflow, to be reused in other repositories.

  The workflow requires github app to operate on, to be able to overcome branch protections set.


4.1.1 (2025-09-26)
==================

Bugfixes
--------

- Fix lefover non-existing reference.


4.1.0 (2025-09-26)
==================

Features
--------

- Pytest tests shared workflow now accepts a json object with environment variables to set for the test command to run with.


4.0.1 (2025-09-11)
==================

Features
--------

- pipenv command is not cross-platform compatible
  by replacing unix specific `which python` with cross platform pyhon call.


4.0.0 (2025-08-19)
==================

Features
--------

- Add `allow-prereleases` flag which will be passed to pre-releases. This in turn allows to test code against unreleased yet python versions. (Like 3.14 at the moment)


Deprecations and Removals
-------------------------

- Removed linters shared workflow. pre-commit is good enough, and it'll limit the complexity.


3.1.1 (2025-05-17)
==================

Misc
----

- Deduplicate pipenv code


3.1.0 (2025-05-15)
==================

Features
--------

- Added separate composite actions for pipenv, one to run command within pipenv, and other to set up pipenv environment


Misc
----

- Fix automerge
- Update tbump configuration


3.0.2 (2025-02-17)
==================

Bugfixes
--------

- Fixed issue where pr-check would look for newsfragments between current and main branch, not between a target branch.


3.0.1 (2025-02-14)
==================

Bugfixes
--------

- Fix shared-pr-check


3.0.0 (2025-02-14)
==================

Features
--------

- Added shared-automerge workflow, with dependabot and pre-commit bots listed as excep[tions for newsfragments.
- Separated pre-commit linter into it's own shared workflow


Deprecations and Removals
-------------------------

- Renamed all shared workflows to start with `shared-` prefix


2.6.0 (2025-02-04)
==================

Features
--------

- Add pre-commit-config

  Also update merge me workflows to take pre-commit into account.


2.5.1 (2025-02-03)
==================

Bugfixes
--------

- Fixed paramter for tunring on/off pre-commit linter.


2.5.0 (2025-01-30)
==================

Features
--------

- Ability to run pre-commit


Misc
----

- Do not use --skip-lock flag in scripts.


2.4.8 (2024-10-09)
==================

Features
--------

- Moved most of the default Python version to 3.13
  Dropped python 3.8 from default set of pythons


2.4.7 (2024-05-08)
==================

Misc
----

- `#173 <https://github.com/fizyk/actions-reuse/issues/173>`__


2.4.6 (2024-05-08)
==================

Misc
----

- `#172 <https://github.com/fizyk/actions-reuse/issues/172>`__


2.4.5 (2024-05-08)
==================

Misc
----

- `#171 <https://github.com/fizyk/actions-reuse/issues/171>`__


2.4.4 (2024-03-15)
==================

Misc
----

- `#160 <https://github.com/fizyk/actions-reuse/issues/160>`__


2.4.3 (2024-03-15)
==================

No significant changes.


2.4.2 (2023-10-26)
==================

Features
--------

- Ability to make caching optional (`#140 <https://github.com/fizyk/actions-reuse/issues/140>`__)


2.4.1 (2023-10-23)
==================

Bugfixes
--------

- If PKG_CONFIG_PATH is set, then work around setup-python and extend it with original value. (`#139 <https://github.com/fizyk/actions-reuse/issues/139>`__)


2.4.0 (2023-10-03)
==================

Features
--------

- Use Python 3.12 by default, drop 3.7 for default set of python versions. (`#138 <https://github.com/fizyk/actions-reuse/issues/138>`__)


2.3.2 (2023-09-11)
==================

Misc
----

- `#137 <https://github.com/fizyk/actions-reuse/issues/137>`__


2.3.1 (2023-09-08)
==================

Bugfixes
--------

- fix pipenv caching - use Pipfile for dependency cache not Pipfile.lock which might not be present (`#133 <https://github.com/fizyk/actions-reuse/issues/133>`__)


2.3.0 (2023-09-08)
==================

Features
--------

- Store Pipfile.lock as an artifact if it's not versioned. (`#128 <https://github.com/fizyk/actions-reuse/issues/128>`__)
- Cache pipenv dependencies (`#129 <https://github.com/fizyk/actions-reuse/issues/129>`__)
- Cache `Pipfile.lock` if it's not versioned in git -
  this will help provide reproducible builds, and allows
  to remove `--skip-lock` flags from pipenv install commands.. (`#129 <https://github.com/fizyk/actions-reuse/issues/129>`__)


2.2.1 (2023-07-12)
==================

Bugfixes
--------

- Trigger rstcheck on rstcheck flag not rst one. (`#123 <https://github.com/fizyk/actions-reuse/issues/123>`__)


2.2.0 (2023-07-12)
==================

Features
--------

- Added support for rstcheck rst linter (`#120 <https://github.com/fizyk/actions-reuse/issues/120>`__)


Misc
----

- `#117 <https://github.com/fizyk/actions-reuse/issues/117>`__


2.1.2 (2023-05-20)
==================

Deprecations and Removals
-------------------------

- Revert trusted publishers, it's still not supported for reusable workflows. (`#111 <https://github.com/fizyk/actions-reuse/issues/111>`__)


2.1.1 (2023-05-19)
==================

Bugfixes
--------

- Removed unneeded secrets fro pypi workflow (`#110 <https://github.com/fizyk/actions-reuse/issues/110>`__)


2.1.0 (2023-05-19)
==================

Features
--------

- Migrate pypi workflow to trusted publishers (`#109 <https://github.com/fizyk/actions-reuse/issues/109>`__)


2.0.0 (2023-05-16)
==================

Features
--------

- Added support to run ruff linter (`#97 <https://github.com/fizyk/actions-reuse/issues/97>`__)
- Have all linters turned off by default. Turning them on explicitly would be much more sane. (`#98 <https://github.com/fizyk/actions-reuse/issues/98>`__)
- Run all actions on pipenv by default instead of pip. (`#99 <https://github.com/fizyk/actions-reuse/issues/99>`__)


Deprecations and Removals
-------------------------

- Removed pipenv option. Now pipenv is used by default and actions only fall back to pip if requirements file is being passed. (`#99 <https://github.com/fizyk/actions-reuse/issues/99>`__)


1.7.1 (2023-03-06)
==================

Bugfixes
--------

- Fix incorrect parameter type bool -> boolean (`#92 <https://github.com/fizyk/actions-reuse/issues/92>`__)


1.7.0 (2023-02-27)
==================

Features
--------

- Ability to store built package as pipeline artifacts. (`#90 <https://github.com/fizyk/actions-reuse/issues/90>`__)
- Be able to configure codecov's `fail_on_ci_error` - defaults to false. (`#91 <https://github.com/fizyk/actions-reuse/issues/91>`__)


1.6.4 (2022-12-21)
==================

Features
--------

- Add your info here (`#85 <https://github.com/fizyk/actions-reuse/issues/85>`__)


1.6.3 (2022-12-05)
==================

Features
--------

- Switch to build package building system (`#82 <https://github.com/fizyk/actions-reuse/issues/82>`__)


1.6.2 (2022-11-29)
==================

Bugfixes
--------

- Secrets have no type - fixed automerge-shared secrets definition. (`#79 <https://github.com/fizyk/actions-reuse/issues/79>`__)


Misc
----

- `#78 <https://github.com/fizyk/actions-reuse/issues/78>`__


1.6.1 (2022-11-29)
==================

Bugfixes
--------

- Add your info here (`#77 <https://github.com/fizyk/actions-reuse/issues/77>`__)


1.6.0 (2022-11-29)
==================

Features
--------

- Add `automerge-shared` shared workflow to re-usable workflows. (`#76 <https://github.com/fizyk/actions-reuse/issues/76>`__)


Misc
----

- `#74 <https://github.com/fizyk/actions-reuse/issues/74>`__, `#75 <https://github.com/fizyk/actions-reuse/issues/75>`__


1.5.2 (2022-11-25)
==================

Features
--------

- Removed pylint-paths parameters and now running pylint with `pylint --recursive y .` command.
  Any ignores can be set in .pylintrc file. (`#72 <https://github.com/fizyk/actions-reuse/issues/72>`__)


1.5.1 (2022-11-24)
==================

Bugfixes
--------

- Removed the ability to set up cover package's paths/names. use .coveragerc for that instead. (`#71 <https://github.com/fizyk/actions-reuse/issues/71>`__)


1.5.0 (2022-11-24)
==================

Features
--------

- Ability to set paths for linters (`#70 <https://github.com/fizyk/actions-reuse/issues/70>`__)


Misc
----

- `#68 <https://github.com/fizyk/actions-reuse/issues/68>`__, `#69 <https://github.com/fizyk/actions-reuse/issues/69>`__


1.4.1 (2022-11-18)
==================

Features
--------

- pipenv template, linters-python and tests-pytests accepts `pipenv-install-options`
  for additional pipenv install options. Might allow adding ie. `--skip-lock`. (`#67 <https://github.com/fizyk/actions-reuse/issues/67>`__)


1.4.0 (2022-11-08)
==================

Misc
----

- `#65 <https://github.com/fizyk/actions-reuse/issues/65>`__
