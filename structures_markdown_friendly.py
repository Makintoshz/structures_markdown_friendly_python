# python3 structures_markdown_friendly.py
import os

def build_tree(dir_path, prefix=""):
    lines = []
    try:
        entries = sorted(e for e in os.listdir(dir_path) if e != ".DS_Store")
    except PermissionError:
        return [f"{prefix}┗ [Permission Denied]"]
    for i, item in enumerate(entries):
        is_last = i == len(entries) - 1
        full_path = os.path.join(dir_path, item)
        is_dir = os.path.isdir(full_path)
        icon = "📂" if is_dir else "📄"
        lines.append(f"{prefix}{'┗' if is_last else '┣'} {icon} {item}")
        if is_dir:
            children = build_tree(full_path, prefix + ("  " if is_last else "┃ "))
            lines.extend(children)
            if not is_last and children:
                lines.append(f"{prefix}┃")
    return lines

root_path = "demo"
tree_lines = [f"📂 {os.path.basename(root_path)}", "┃"] + build_tree(root_path)

with open("structure.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(tree_lines) + "\n")

print("Saved to structure.txt")
