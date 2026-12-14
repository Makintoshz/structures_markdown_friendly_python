# python3 structures_markdown_friendly.py
import os

def build_tree(dir_path, indent=""):
    lines = [f"{indent}- {os.path.basename(dir_path)}"]
    indent += "  "
    try:
        for item in sorted(os.listdir(dir_path)):
            if item == ".DS_Store":
                continue
            full_path = os.path.join(dir_path, item)
            if os.path.isdir(full_path):
                lines.extend(build_tree(full_path, indent))
            else:
                lines.append(f"{indent}- {item}")
    except PermissionError:
        lines.append(f"{indent}- [Permission Denied]")
    return lines

root_path = "demo"
tree_lines = build_tree(root_path)

with open("structure.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(tree_lines))

print("Saved to structure.txt")
