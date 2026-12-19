# /// script
# dependencies = ["nox>=2025.2.9"]
# ///

import os
import pathlib

import nox

nox.needs_version = ">=2025.2.9"

PYPROJECT = nox.project.load_toml("pyproject.toml")
PYTHON_VERSIONS = nox.project.python_versions(PYPROJECT)


@nox.session(python=PYTHON_VERSIONS)
def test(session: nox.Session) -> None:
    """Run the test suite."""
    session.install(".", *nox.project.dependency_groups(PYPROJECT, "test"))
    session.run("pytest")


@nox.session
def lint(session: nox.Session) -> None:
    """Run linters and type checkers."""
    session.install(".", *nox.project.dependency_groups(PYPROJECT, "lint"))
    session.run("ruff", "check", ".")
    session.run("black", "--check", ".")
    session.run("mypy", ".")
    session.run("stubtest", "microvenv")


@nox.session
def docs(session: nox.Session) -> None:
    """Build the documentation."""
    docs_path = pathlib.Path("docs")
    session.install(".", *nox.project.dependency_groups(PYPROJECT, "doc"))
    session.debug("Recording `microvenv --help`")
    out = session.run("python", "-m", "microvenv", "--help", silent=True)
    with open(docs_path / "help.txt", "w", encoding="utf-8") as file:
        file.write(out.strip())
    session.run(
        "sphinx-build",
        "-j",
        "auto",
        "-W",
        os.fsdecode(docs_path),
        os.fsdecode(docs_path / "_build"),
    )


if __name__ == "__main__":
    nox.main()
