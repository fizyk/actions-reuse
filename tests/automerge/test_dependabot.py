"""Tests for ``automerge.dependabot``, against real commit messages where there are some."""

import logging

import pytest

from automerge.dependabot import (
    decide,
    extract_latest_major_from_range,
    is_major_bump,
    read_version_ranges,
    read_versions,
)
from builders import dependabot_body, entry
from commit_messages import (
    OAUTHLIB_BODY,
    OAUTHLIB_HEADLINE,
    SETUP_UV_BODY,
    SETUP_UV_HEADLINE,
    URLLIB3_BODY,
    URLLIB3_HEADLINE,
    UV_BUILD_BODY,
    UV_BUILD_HEADLINE,
    ZIZMOR_BODY,
    ZIZMOR_HEADLINE,
    ZIZMOR_PREFIXED_BODY,
    ZIZMOR_PREFIXED_HEADLINE,
    ZOD_BODY,
    ZOD_HEADLINE,
)


@pytest.mark.parametrize(
    ("headline", "body", "arm"),
    [
        pytest.param(
            "Bump pytest from 9.1.0 to 9.1.1",
            dependabot_body(entry("pytest", "9.1.1", "semver-patch")),
            True,
            id="semver-patch",
        ),
        pytest.param(
            "Bump pytest from 9.0.0 to 9.1.0",
            dependabot_body(entry("pytest", "9.1.0", "semver-minor")),
            True,
            id="semver-minor",
        ),
        pytest.param(
            "Bump pytest from 8.4.0 to 9.0.0",
            dependabot_body(entry("pytest", "9.0.0", "semver-major")),
            False,
            id="semver-major",
        ),
        pytest.param(SETUP_UV_HEADLINE, SETUP_UV_BODY, True, id="grouped-minor"),
        pytest.param(
            "Bump the python group with 2 updates",
            dependabot_body(entry("pytest", "9.1.1", "semver-patch"), entry("towncrier", "27.0.0", "semver-major")),
            False,
            id="grouped-with-a-major",
        ),
        pytest.param(
            "Bump the python group with 2 updates",
            dependabot_body(entry("pytest", "9.1.1", "semver-patch"), entry("urllib3", "2.8.0")),
            False,
            id="grouped-with-an-entry-missing-its-update-type",
        ),
        pytest.param(URLLIB3_HEADLINE, URLLIB3_BODY, True, id="security-minor"),
        pytest.param(OAUTHLIB_HEADLINE, OAUTHLIB_BODY, False, id="security-major"),
        pytest.param(
            "Bump left-pad from 0.1.0 to 0.2.0", dependabot_body(entry("left-pad", "0.2.0")), False, id="security-0.x-minor"
        ),
        pytest.param(
            "Bump left-pad from 0.1.0 to 0.1.1", dependabot_body(entry("left-pad", "0.1.1")), True, id="security-0.x-patch"
        ),
        pytest.param("Bump left-pad from 1 to 2", dependabot_body(entry("left-pad", "2")), False, id="security-bare-major"),
        pytest.param("Bump left-pad from 1 to 1.1", dependabot_body(entry("left-pad", "1.1")), True, id="security-bare-minor"),
        pytest.param(
            "Bump https://github.com/tox-dev/pyproject-fmt from v0.16.7 to 0.16.8",
            dependabot_body(entry("https://github.com/tox-dev/pyproject-fmt", "0.16.8")),
            True,
            id="pre-commit-v-prefix",
        ),
        pytest.param(ZIZMOR_HEADLINE, ZIZMOR_BODY, True, id="pre-commit-shortened-headline"),
        pytest.param(
            ZIZMOR_PREFIXED_HEADLINE, ZIZMOR_PREFIXED_BODY, True, id="pre-commit-bumps-line-with-more-sentences"
        ),
        pytest.param(
            "build(deps): Bump pytest from 8.4.0 to 9.0.0",
            dependabot_body(entry("pytest", "9.0.0")),
            False,
            id="conventional-commit-prefix-major",
        ),
        pytest.param(
            "Bump sphinx from 8.1.0 to 8.2.0 in /docs",
            dependabot_body(entry("sphinx", "8.2.0")),
            True,
            id="directory-suffix",
        ),
        pytest.param(
            "Bump sphinx from 8.1.0 to 9.0.0 in /docs",
            dependabot_body(entry("sphinx", "9.0.0")),
            False,
            id="directory-suffix-major",
        ),
        pytest.param(
            "Bump the pip group across 1 directory with 2 updates",
            dependabot_body(entry("urllib3", "2.8.0"), entry("oauthlib", "4.0.0")),
            False,
            id="grouped-security",
        ),
        pytest.param(
            "Bump left-pad from 1.0.0 to 1.1.0rc1", dependabot_body(entry("left-pad", "1.1.0rc1")), False, id="prerelease"
        ),
        pytest.param(
            "Bump left-pad from 4d3c1b2 to 9e8f7a6",
            dependabot_body(entry("left-pad", "9e8f7a6")),
            False,
            id="git-sha",
        ),
        pytest.param(
            "Bump https://github.com/example/very-long-hook-repository-name",
            dependabot_body(entry("https://github.com/example/very-long-hook-repository-name", "abc1234")),
            False,
            id="shortened-headline-without-versions",
        ),
        pytest.param("Bump left-pad from 1.0.0 to 1.0.1", "", False, id="no-metadata"),
        pytest.param("Bump a", "Updates `a` from 1 to 1.1", False, id="updates-without-metadata"),
        pytest.param(
            "Bump a", dependabot_body(entry("a", "1.1"), bumps="Updates `a` from 1 to 1.1"),
            True, id="single-updates-line",
        ),
        pytest.param(UV_BUILD_HEADLINE, UV_BUILD_BODY, True, id="requirement-0.x-minor"),
        pytest.param(
            "Update sphinx requirement from <8.2,>=8.1 to >=8.1,<8.3 in /docs",
            dependabot_body(entry("sphinx", "8.2.0")),
            True,
            id="requirement-directory-suffix",
        ),
        pytest.param(
            "Update pytest requirement from <9,>=8.4 to >=8.4,<10",
            dependabot_body(entry("pytest", "9.0.0")),
            False,
            id="requirement-major",
        ),
        pytest.param(
            "Update left-pad requirement from ^1.2.0 to ^2.0.0",
            dependabot_body(entry("left-pad", "2.0.0")),
            False,
            id="requirement-unsupported-operator",
        ),
        pytest.param(
            "Update left-pad requirement from ~=1.2 to ~=1.3",
            dependabot_body(entry("left-pad", "1.3.0")),
            True,
            id="requirement-compatible-minor",
        ),
        pytest.param(
            "Update left-pad requirement from <2 to <2.1",
            dependabot_body(entry("left-pad", "2.0.1")),
            False,
            id="requirement-exclusive-bound-into-a-new-major",
        ),
        pytest.param(
            "Update left-pad requirement from <1.3,>=1.2 to ^1.4",
            dependabot_body(entry("left-pad", "1.4.0")),
            False,
            id="requirement-unreadable-new-range",
        ),
        pytest.param(
            "Update left-pad requirement from <1.3,>=1.2 to >=1.2,<1.4",
            "",
            False,
            id="requirement-no-metadata",
        ),
        pytest.param(
            "Update left-pad requirement from <1.3,>=1.2 to >=1.2,<1.4",
            dependabot_body(entry("left-pad", "1.3.0"), entry("right-pad", "1.3.0")),
            False,
            id="requirement-several-dependencies",
        ),
    ],
)
def test_decide(headline: str, body: str, arm: bool) -> None:
    assert decide(headline, body).arm is arm


@pytest.mark.parametrize(
    ("headline", "body", "reason"),
    [
        (URLLIB3_HEADLINE, URLLIB3_BODY, "bumps 2.7.0 to 2.8.0, not a major version bump."),
        (OAUTHLIB_HEADLINE, OAUTHLIB_BODY, "bumps 3.3.1 to 4.0.0, a major version bump, skipping."),
        (ZIZMOR_HEADLINE, ZIZMOR_BODY, "bumps 1.30.0 to 1.30.1, not a major version bump."),
        (ZIZMOR_PREFIXED_HEADLINE, ZIZMOR_PREFIXED_BODY, "bumps 1.31.1 to 1.32.0, not a major version bump."),
        (
            "Bump sphinx from 8.1.0 to 8.2.0 in /docs",
            dependabot_body(entry("sphinx", "8.2.0")),
            "bumps 8.1.0 to 8.2.0, not a major version bump.",
        ),
        (SETUP_UV_HEADLINE, SETUP_UV_BODY, "is solely minor or patch version bumps."),
        (
            "Bump pytest from 8.4.0 to 9.0.0",
            dependabot_body(entry("pytest", "9.0.0", "semver-major")),
            "is not solely minor or patch version bumps, skipping.",
        ),
        ("Bump x", "", "has no update type and no versions to compare, skipping."),
        (UV_BUILD_HEADLINE, UV_BUILD_BODY, "widens <0.13,>=0.12 to >=0.12,<0.14, not a new major version."),
        (
            "Update pytest requirement from <9,>=8.4 to >=8.4,<10",
            dependabot_body(entry("pytest", "9.0.0")),
            "widens <9,>=8.4 to >=8.4,<10, a new major version, skipping.",
        ),
        (
            "Update x requirement from ~=1.2,<3 to >=1.2,<4",
            dependabot_body(entry("x", "2.0.0")),
            "widens ~=1.2,<3 to >=1.2,<4, a new major version, skipping.",
        ),
        (
            "Update x requirement from >=1,<3,!=2.* to >=1,<4",
            dependabot_body(entry("x", "2.0.0")),
            "widens >=1,<3,!=2.* to >=1,<4, a new major version, skipping.",
        ),
        ("Update x requirement from <1.3 to <1.4", "", "does not update exactly one requirement, skipping."),
        (
            "Update x requirement from * to *",
            dependabot_body(entry("x", "1.3.0")),
            "has a range * that does not read cleanly, skipping.",
        ),
        (
            "Update x requirement from <1.3 to ^1.4",
            dependabot_body(entry("x", "1.4.0")),
            "has a range ^1.4 that does not read cleanly, skipping.",
        ),
    ],
)
def test_decide_reason(headline: str, body: str, reason: str) -> None:
    """The versions are read without their ``v`` and without a directory suffix."""
    assert decide(headline, body).reason == reason


@pytest.mark.parametrize(
    ("headline", "body", "versions"),
    [
        (URLLIB3_HEADLINE, URLLIB3_BODY, ("2.7.0", "2.8.0")),
        ("Bump sphinx from 8.1.0 to 8.2.0 in /docs", "", ("8.1.0", "8.2.0")),
        ("Bump hook from v0.16.7 to 0.16.8", "", ("0.16.7", "0.16.8")),
        # A conventional-commit prefix comes before `Bump`.
        ("build(deps): Bump x from 1.0 to 1.1", "", ("1.0", "1.1")),
        ("chore: Bump x from 1.0 to 1.1 in /docs", "", ("1.0", "1.1")),
        ("feat(deps)!: Bump x from 1.0 to 2.0", "", ("1.0", "2.0")),
        ("build(deps): Bump x", "", None),
        # The headline is cut short, so the body's `Bumps` line is read instead.
        (ZIZMOR_HEADLINE, ZIZMOR_BODY, ("1.30.0", "1.30.1")),
        # Only the first `Bumps` line counts.
        ("Bump x", "Bumps [x](u) from 1.0 to 1.1.\nBumps [x](u) from 1.0 to 2.0.", ("1.0", "1.1")),
        # The release note may add sentences after the versions.
        (ZIZMOR_PREFIXED_HEADLINE, ZIZMOR_PREFIXED_BODY, ("1.31.1", "1.32.0")),
        ("Bump x", "Bumps [x](u) from 1.0 to 1.1.0rc1. More.", None),
        ("Bump x from 1.0.0 to 1.1.0rc1", "", None),
        ("Bump x", "", None),
        ("Bump x", "Bumps [x](u) from 1.0 to 1.1", None),
    ],
)
def test_read_versions(headline: str, body: str, versions: tuple[str, str] | None) -> None:
    assert read_versions(headline, body) == versions


@pytest.mark.parametrize(
    ("headline", "version_ranges"),
    [
        (UV_BUILD_HEADLINE, ("<0.13,>=0.12", ">=0.12,<0.14")),
        ("Update sphinx requirement from <8.2,>=8.1 to >=8.1,<8.3 in /docs", ("<8.2,>=8.1", ">=8.1,<8.3")),
        ("Bump x from 1.0 to 1.1", None),
    ],
)
def test_read_version_ranges(headline: str, version_ranges: tuple[str, str] | None) -> None:
    assert read_version_ranges(headline) == version_ranges


@pytest.mark.parametrize(
    ("old", "new", "major"),
    [
        ("1.2.3", "1.2.4", False),
        ("1.2.3", "1.3.0", False),
        ("1.2.3", "2.0.0", True),
        ("2.0.0", "1.9.0", True),
        ("0.1.0", "0.1.1", False),
        ("0.1.0", "0.2.0", True),
        ("0", "0.0.1", False),
        ("0", "0.1", True),
        ("1", "1.1", False),
    ],
)
def test_is_major_bump(old: str, new: str, major: bool) -> None:
    """Before 1.0 the minor version is the breaking one; a missing minor reads as 0."""
    assert is_major_bump(old, new) is major


@pytest.mark.parametrize(
    ("requirement", "major"),
    [
        ("<0.13,>=0.12", 0),
        (">=8.4,<10", 9),
        ("<2", 1),
        ("<2.0.0", 1),
        ("<2.1", 2),
        ("<=2", 2),
        ("~=1.2", 1),
        ("== 1.2.3", 1),
        ("1.2.*", 1),
        (">=1.0,!=3.0", 1),
        # Only a prefix exclusion of a whole major rules that major out.
        (">=1,<3,!=2.*", 1),
        (">=1,<3,!=2.1.*", 2),
        (">=1,<3,!=2.0", 2),
        ("<1,!=0.*", None),
        # Constraints joined by a comma all hold at once.
        ("~=1.2,<3", 1),
        ("==1.2.3,<5", 1),
        (">=3,<2", None),
        (">=2,<3,!=2.*", None),
        (">=1.2, <2", 1),
        # Syntax not known to read correctly, other ecosystems' included, gives no major.
        ("^1.2.0", None),
        ("~> 1.2", None),
        ("1.0.0-beta.2 <1.1.0", None),
        ("1.2 - 2.3", None),
        ("^1.2 | ^2.0", None),
        ("^1.2.0 || ^2.0.0", None),
        (">=1.2;python_version<'3.12'", None),
        ("latest", None),
        ("v1.2", 1),
        # A pre-release or build suffix belongs to its version, numbers and all.
        (">=1.0.0-beta.2,<1.1.0", 1),
        (">=1.0.0b2,<1.1", 1),
        (">=1.0.post1,<1.1", 1),
        ("1.0.0+build.7", 1),
        ("*", None),
        ("", None),
    ],
)
def test_extract_latest_major_from_range(requirement: str, major: int | None) -> None:
    """An exclusive bound on a bare major allows the major before it; ``!=`` allows nothing."""
    assert extract_latest_major_from_range(requirement) == major


def test_decide_logs_the_requirement_reading(caplog: pytest.LogCaptureFixture) -> None:
    with caplog.at_level(logging.DEBUG, logger="automerge.dependabot"):
        decide("Update x requirement from >=1,<3,!=2.* to >=1,<4", dependabot_body(entry("x", "2.0.0")))
    assert caplog.messages == [
        "No update-type, judging 'Update x requirement from >=1,<3,!=2.* to >=1,<4' as a requirement range update.",
        "Range '>=1,<3,!=2.*': floors [1], caps [2], excluded majors {2}.",
        "Range '>=1,<4': floors [1], caps [3], excluded majors set().",
        "Newest major allowed: 1 before, 3 after.",
    ]


def test_range_logs_why_it_does_not_read(caplog: pytest.LogCaptureFixture) -> None:
    with caplog.at_level(logging.DEBUG, logger="automerge.dependabot"):
        assert extract_latest_major_from_range("^1.2") is None
    assert caplog.messages == ["Range '^1.2' is not comma-joined Python constraints."]


def test_grouped_major_names_the_dependency() -> None:
    decision = decide(ZOD_HEADLINE, ZOD_BODY)
    assert not decision.arm
    assert decision.reason == "bumps zod 3.25.76 to 4.6.7, a major version bump, skipping."


def test_grouped_minors() -> None:
    assert decide(ZOD_HEADLINE, ZOD_BODY.replace("4.6.7", "3.26.0")).arm


def test_grouped_update_across_directories_without_types() -> None:
    body = SETUP_UV_BODY.replace("  update-type: version-update:semver-minor\n", "")
    assert decide(SETUP_UV_HEADLINE, body).arm


@pytest.mark.parametrize(
    ("updates", "arm"),
    [
        pytest.param("", False, id="missing"),
        pytest.param("Updates `b` from v2.0 to v2.1", True, id="minor"),
        pytest.param("Updates `b` from 0.1 to 0.2", False, id="breaking-before-1.0"),
        pytest.param("Updates `b` from 2.0 to 2.1rc1", False, id="prerelease"),
        pytest.param("Updates `c` from 2.0 to 2.1", False, id="wrong-name"),
        pytest.param("Updates `b` from 2.0 to 2.1\nUpdates `c` from 1 to 1.1", False, id="extra"),
        pytest.param("Updates `b` from 2.0 to 2.1\nUpdates `b` from 2.0 to 2.1", True, id="identical"),
        pytest.param("Updates `b` from 2.0 to 2.1\nUpdates `b` from 2.0 to 2.2", False, id="conflict"),
        pytest.param("Updates `b` from 2.0 to 2.1\nUpdates `b` from 2.0 to 3.0rc1", False, id="ambiguous"),
    ],
)
def test_grouped_versions(updates: str, arm: bool) -> None:
    body = dependabot_body(entry("a", "1.1"), entry("b", "2.1"), bumps=f"Updates `a` from 1 to 1.1\n{updates}")
    assert decide("Bump a and b", body).arm is arm
