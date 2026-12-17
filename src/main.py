import os
import shutil
import sys
from markdown_to_html_node import markdown_to_blocks, block_to_block_type, BlockType, markdown_to_html_node

origin_path = "static"
destination_path = "docs"
cont = "content"
template = "template.html"
if len(sys.argv) > 1:
    basepath = sys.argv[1]
else:
    basepath = "/"

def main() -> None:
    copy_files(origin_path, destination_path)
    generate_site(cont, destination_path)

def copy_files(origin: str, destination: str) -> None:
    # Clear destination
    if os.path.exists(destination):
        shutil.rmtree(destination)
    os.mkdir(destination)
    # List items in source
    items = os.listdir(origin)
    for item in items:
        temp = os.path.join(origin, item)
        # If file, copy it
        if os.path.isfile(temp):
            shutil.copy(temp, destination)
        # If dir, recursively call function
        elif os.path.isdir(temp):
            copy_files(temp, os.path.join(destination, item))
    return

def extract_title(md: str) -> str:
    md_blocks = markdown_to_blocks(md)
    title = ""
    for block in md_blocks:
        if block_to_block_type(block) is BlockType.HEADING:
            if block.startswith("# "):
                title = block[2:]
    if not title:
        raise Exception("No h1 header found")
    return title

def generate_page(from_path: str, template_path: str, dest_path: str) -> None:
    print(f"Generating page from {from_path} to {dest_path} using {template_path}.")

    with open(from_path, "r", encoding="utf-8") as f:
        source_doc = f.read()

    with open(template_path, "r", encoding="utf-8") as f:
        template_doc = f.read()

    # Find title and html
    html = markdown_to_html_node(source_doc).to_html() 
    title = extract_title(source_doc)

    interm = template_doc.replace("{{ Title }}", title)
    path1 = interm.replace("{{ Content }}", html)
    path2 = path1.replace(f'href="/', f'href="{basepath}')
    final = path2.replace(f'src="/', f'src="{basepath}')

    with open(dest_path, "w", encoding="utf-8") as f:
        f.write(final)

    return

def generate_site(origin: str, dest: str) -> None:
    if not os.path.exists(dest):
        os.mkdir(dest)
    items = os.listdir(origin)
    for item in items:
        temp = os.path.join(origin, item)
        if os.path.isfile(temp):
            dest_file = item.rstrip(".md")
            dest_file += ".html"
            generate_page(temp, template, os.path.join(dest, dest_file))
        elif os.path.isdir(temp):
            generate_site(temp, os.path.join(dest, item))
    
    return

main()