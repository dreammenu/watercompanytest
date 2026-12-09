from pathlib import Path
import re
import json
import sys

BUNDLE = Path(
    "South_Weald_Water_v0.7_FINAL_COPY_PASTE_SOURCE.md"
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
}

ALLOWED_FILES = {
    ".gitignore",
    "README.md",
    "requirements.txt",
    "vercel.json",
    "pytest.ini",
    "pyproject.toml",
    "MANUAL_COPY_MANIFEST.md",
}

PROTECTED = {
    ".github/workflows/install-source-bundle.yml",
    "scripts/install_bundle.py",
}

def main():
    if not BUNDLE.is_file():
        sys.exit("ERROR: Source bundle missing")

    lines = BUNDLE.read_text(
        encoding="utf-8"
    ).splitlines(keepends=True)

    files = {}
    current = None
    collecting = False
    fence_size = 0
    content = []

    for line in lines:
        stripped = line.rstrip("\r\n")

        if collecting:
            if re.fullmatch(
                r"`{" + str(fence_size) + r",}\s*",
                stripped
            ):
                if current in files:
                    sys.exit(
                        f"ERROR: Duplicate file: {current}"
                    )

                files[current] = "".join(content)
                current = None
                collecting = False
                content = []
                fence_size = 0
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
        sys.exit("ERROR: Unclosed code block")

    print(f"Found {len(files)} source files")

    if len(files) < 10:
        sys.exit("ERROR: Incomplete extraction")

    missing = REQUIRED - set(files)

    if missing:
        sys.exit(f"ERROR: Missing files: {missing}")

    for name in files:
        path = Path(name)

        if (
            path.is_absolute()
            or ".." in path.parts
            or name in PROTECTED
        ):
            sys.exit(f"ERROR: Unsafe path: {name}")

        if (
            path.parts[0] not in ALLOWED_ROOTS
            and name not in ALLOWED_FILES
        ):
            sys.exit(
                f"ERROR: Unexpected file: {name}"
            )

    # Validate configuration before writing files.
    json.loads(files["vercel.json"])

    for name, text in files.items():
        path = Path(name)

        path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        path.write_text(
            text,
            encoding="utf-8"
        )

        print(f"Installed: {name}")

    print("INSTALLATION SUCCESSFUL")

if __name__ == "__main__":
    main()
    