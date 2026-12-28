import os
import urllib.parse
from pathlib import Path

IGNORE_DIRS = {".git", ".github", "__pycache__", "node_modules", ".venv", "venv"}
IGNORE_FILES = {".DS_Store"}
IGNORE_EXTENSIONS = {".frx", ".pyc"}
SHOW_DOTFILES = {".gitignore", ".gitattributes"}

EXTENSION_ICONS = {
    # VBA & VBScript
    ".vba": "📊",
    ".bas": "📊",
    ".cls": "🧩",
    ".frm": "🪟",
    ".vbs": "📜",
    # Python & SQL
    ".py": "🐍",
    ".sql": "🗄️",
    # Scratch
    ".sb3": "🐱",
    ".sb2": "🐱",
    # Docs & Config
    ".md": "📝",
    ".txt": "📃",
    ".json": "⚙️",
    ".yml": "⚙️",
    ".yaml": "⚙️",
    ".csv": "📑",
    ".xlsx": "📗",
    ".xlsm": "📗",
}

DEFAULT_FILE_ICON = "📄"


def get_file_icon(entry: Path) -> str:
    if entry.name in SHOW_DOTFILES:
        return "🔧"
    return EXTENSION_ICONS.get(entry.suffix.lower(), DEFAULT_FILE_ICON)


def build_html_tree(directory: Path, root_path: Path, is_root: bool = False) -> str:
    entries = sorted(
        directory.iterdir(),
        key=lambda p: (not p.is_dir(), p.name.lower()),
    )

    items = []
    for entry in entries:
        if entry.name.startswith(".") and entry.name not in SHOW_DOTFILES:
            continue
        if entry.is_dir() and entry.name in IGNORE_DIRS:
            continue
        if entry.is_file() and (
            entry.name in IGNORE_FILES or entry.suffix.lower() in IGNORE_EXTENSIONS
        ):
            continue

        rel_path = entry.relative_to(root_path).as_posix()
        encoded_path = urllib.parse.quote(rel_path)

        if entry.is_dir():
            sub_tree = build_html_tree(entry, root_path)
            items.append(
                f"<li>\n"
                f"  <details>\n"
                f"    <summary>📁 <b>{entry.name}</b></summary>\n"
                f"    {sub_tree}\n"
                f"  </details>\n"
                f"</li>"
            )
        else:
            icon = get_file_icon(entry)
            items.append(f'<li>{icon} <a href="{encoded_path}">{entry.name}</a></li>')

    inner_html = "\n".join(items)
    if is_root:
        repo_name = os.environ.get("GITHUB_REPOSITORY", root_path.name).split("/")[-1]
        return (
            f"<details open>\n"
            f"  <summary>📁 <b>{repo_name}</b></summary>\n"
            f"  <ul>\n{inner_html}\n  </ul>\n"
            f"</details>"
        )
    return f"<ul>\n{inner_html}\n</ul>"


def update_readme() -> None:
    root = Path(".").resolve()
    readme_path = root / "README.md"
    content = readme_path.read_text(encoding="utf-8")

    start_marker = "<!-- TREE_START -->"
    end_marker = "<!-- TREE_END -->"

    if start_marker not in content or end_marker not in content:
        raise ValueError(
            "Markers <!-- TREE_START --> and <!-- TREE_END --> not found in README.md"
        )

    tree_html = build_html_tree(root, root, is_root=True)
    before = content.split(start_marker)[0]
    after = content.split(end_marker)[1]

    updated_content = f"{before}{start_marker}\n{tree_html}\n{end_marker}{after}"
    readme_path.write_text(updated_content, encoding="utf-8")


if __name__ == "__main__":
    update_readme()
