import os
import urllib.parse
from pathlib import Path

IGNORE_DIRS = {".git", ".github", "__pycache__", "node_modules", ".venv", "venv"}
IGNORE_FILES = {".DS_Store"}
IGNORE_EXTENSIONS = {".frx", ".pyc"}
SHOW_DOTFILES = {".gitignore", ".gitattributes"}

# Full CDN endpoints for SVG icons
DEVICON = "https://jsdelivr.net"
ICONIFY = "https://iconify.design"

FOLDER_SVG = f"{ICONIFY}/vscode-icons/default-folder.svg"
DEFAULT_FILE_SVG = f"{ICONIFY}/vscode-icons/default-file.svg"
CONFIG_SVG = f"{ICONIFY}/vscode-icons/file-type-config.svg"

EXTENSION_SVGS = {
    # VBA & VBScript
    ".vba": f"{DEVICON}/visualbasic/visualbasic-original.svg",
    ".bas": f"{DEVICON}/visualbasic/visualbasic-original.svg",
    ".cls": f"{DEVICON}/visualbasic/visualbasic-original.svg",
    ".frm": f"{DEVICON}/visualbasic/visualbasic-original.svg",
    ".vbs": f"{DEVICON}/visualbasic/visualbasic-plain.svg",
    # Python & SQL
    ".py": f"{DEVICON}/python/python-original.svg",
    ".sql": f"{DEVICON}/azuresqldatabase/azuresqldatabase-original.svg",
    # Ruby, C, C++, C#, Rust & Go (High-contrast colored variants)
    ".rb": f"{DEVICON}/ruby/ruby-original.svg",
    ".c": f"{DEVICON}/c/c-original.svg",
    ".h": f"{DEVICON}/c/c-original.svg",
    ".cpp": f"{DEVICON}/cplusplus/cplusplus-original.svg",
    ".cc": f"{DEVICON}/cplusplus/cplusplus-original.svg",
    ".cxx": f"{DEVICON}/cplusplus/cplusplus-original.svg",
    ".hpp": f"{DEVICON}/cplusplus/cplusplus-original.svg",
    ".cs": f"{DEVICON}/csharp/csharp-original.svg",
    ".rs": f"{ICONIFY}/vscode-icons/file-type-rust.svg",
    ".go": f"{DEVICON}/go/go-original-wordmark.svg",
    # Web & Scripting (Colored variants for Dark Mode)
    ".html": f"{DEVICON}/html5/html5-original.svg",
    ".css": f"{DEVICON}/css3/css3-original.svg",
    ".js": f"{DEVICON}/javascript/javascript-original.svg",
    ".ts": f"{DEVICON}/typescript/typescript-original.svg",
    ".ps1": f"{DEVICON}/powershell/powershell-original.svg",
    ".sh": f"{ICONIFY}/vscode-icons/file-type-shell.svg",
    ".bat": f"{ICONIFY}/vscode-icons/file-type-bat.svg",
    # Scratch
    ".sb3": f"{ICONIFY}/vscode-icons/file-type-scratch.svg",
    ".sb2": f"{ICONIFY}/vscode-icons/file-type-scratch.svg",
    # Data, Office, OpenDocument & Docs (High-contrast variants)
    ".md": f"{ICONIFY}/vscode-icons/file-type-markdown.svg",
    ".json": f"{ICONIFY}/vscode-icons/file-type-json.svg",
    ".xml": f"{DEVICON}/xml/xml-original.svg",
    ".yml": f"{DEVICON}/yaml/yaml-original.svg",
    ".yaml": f"{DEVICON}/yaml/yaml-original.svg",
    ".csv": f"{ICONIFY}/vscode-icons/file-type-excel.svg",
    ".xlsx": f"{ICONIFY}/vscode-icons/file-type-excel.svg",
    ".xlsm": f"{ICONIFY}/vscode-icons/file-type-excel.svg",
    ".ods": f"{ICONIFY}/vscode-icons/file-type-ods.svg",
    ".odt": f"{ICONIFY}/vscode-icons/file-type-odt.svg",
    ".pdf": f"{ICONIFY}/vscode-icons/file-type-pdf2.svg",
}


def img_tag(url: str, alt: str = "") -> str:
    return f'<img src="{url}" width="16" height="16" alt="{alt}" align="absmiddle" />'


def get_file_icon(entry: Path) -> str:
    if entry.name in SHOW_DOTFILES:
        return img_tag(CONFIG_SVG, "config")
    svg_url = EXTENSION_SVGS.get(entry.suffix.lower(), DEFAULT_FILE_SVG)
    return img_tag(svg_url, entry.suffix.lstrip("."))


def build_html_tree(directory: Path, root_path: Path, is_root: bool = False) -> str:
    entries = sorted(
        directory.iterdir(),
        key=lambda p: (not p.is_dir(), p.name.lower()),
    )

    folder_icon = img_tag(FOLDER_SVG, "folder")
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
                f"    <summary>{folder_icon} <b>{entry.name}</b></summary>\n"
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
            f"  <summary>{folder_icon} <b>{repo_name}</b></summary>\n"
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
