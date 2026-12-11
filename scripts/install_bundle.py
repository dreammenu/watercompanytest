"""
South Weald Water v0.8
Source Bundle Installer

Extracts application files from a Markdown source bundle.

Target: main
Source: South_Weald_Water_v0.8_COMPLETE_SOURCE.md
"""

from pathlib import Path
import re
import json
import sys
import ast


BUNDLE = Path(
    "South_Weald_Water_v0.8_COMPLETE_SOURCE.md"
)

REQUIRED = {
    "api/index.py",
    "public/index.html",
    "public/app.js",
    "vercel.json",
}

ALLOWED_ROOTS = {
    "api",
    "backend",
    "public",
    ".github",
    "scripts",
    "docs",
}

ALLOWED_FILES = {
    ".gitignore",
    "README.md",
    "requirements.txt",
    "vercel.json",
    "pytest.ini",
    "pyproject.toml",
    "MANUAL_COPY_MANIFEST.md",
    "BUILD_REPORT.md",
}

PROTECTED = {
    ".github/workflows/install-source-bundle.yml",
    "scripts/install_bundle.py",
    "South_Weald_Water_v0.8_COMPLETE_SOURCE.md",
}


def fail(message):
    print(f"ERROR: {message}", file=sys.stderr)
    sys.exit(1)


def extract_files(text):

    files = {}

    current = None
    collecting = False
    fence_size = 0
    content = []

    lines = text.splitlines(keepends=True)

    for line in lines:

        stripped = line.rstrip("\r\n")

        if collecting:

            closing = re.fullmatch(
                r"`{" + str(fence_size) + r",}\s*",
                stripped
            )

            if closing:

                if current in files:
                    fail(f"Duplicate file: {current}")

                files[current] = "".join(content)

                current = None
                collecting = False
                fence_size = 0
                content = []

            else:
                content.append(line)

            continue

        heading = re.fullmatch(
            r"##\s+`([^`]+)`\s*",
            stripped
        )

        if heading:
            current = heading.group(1).strip()
            continue

        opening = re.fullmatch(
            r"(`{3,})[^\r\n]*",
            stripped
        )

        if opening and current:
            collecting = True
            fence_size = len(opening.group(1))
            content = []

    if collecting:
        fail("Unclosed Markdown code block")

    return files


def validate_files(files):

    print(f"Extracted {len(files)} source files")

    if len(files) < 10:
        fail("Incomplete source extraction")

    missing = REQUIRED - set(files)

    if missing:
        fail(
            "Missing required files: "
            + ", ".join(sorted(missing))
        )

    for name, content in files.items():

        path = Path(name)

        if path.is_absolute():
            fail(f"Absolute path not allowed: {name}")

        if ".." in path.parts:
            fail(f"Unsafe path: {name}")

        if name in PROTECTED:
            fail(f"Protected file: {name}")

        if (
            path.parts[0] not in ALLOWED_ROOTS
            and name not in ALLOWED_FILES
        ):
            fail(f"Unexpected destination: {name}")

        if not content.strip():

            if path.name != "__init__.py":
                fail(f"Unexpected empty file: {name}")

    try:
        json.loads(files["vercel.json"])

    except json.JSONDecodeError as error:
        fail(f"Invalid vercel.json: {error}")

    for name, content in files.items():

        if name.endswith(".py") and content.strip():

            try:
                ast.parse(content, filename=name)

            except SyntaxError as error:
                fail(
                    f"Python syntax error in {name}: "
                    f"{error}"
                )


def install_files(files):

    installed = 0

    for name, content in sorted(files.items()):

        path = Path(name)

        # GitHub Actions workflow files are excluded
        # to avoid workflow permission restrictions.

        if (
            len(path.parts) >= 3
            and path.parts[0] == ".github"
            and path.parts[1] == "workflows"
        ):
            print(f"Skipped workflow: {name}")
            continue

        path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        path.write_text(
            content,
            encoding="utf-8"
        )

        installed += 1

        print(f"Installed: {name}")

    if installed == 0:
        fail("No application files installed")

    print()
    print(f"Successfully installed {installed} files")


def main():

    print("=" * 60)
    print("SOUTH WEALD WATER v0.8 INSTALLER")
    print("=" * 60)

    if not BUNDLE.is_file():
        fail(f"Source bundle not found: {BUNDLE}")

    text = BUNDLE.read_text(
        encoding="utf-8"
    )

    print(f"Source bundle size: {len(text)} characters")

    files = extract_files(text)

    validate_files(files)

    install_files(files)

    print()
    print("INSTALLATION SUCCESSFUL")
    print("Version: v0.8")
    print("Target branch: main")
    print("Source extraction and syntax checks passed")


if __name__ == "__main__":
    main()
