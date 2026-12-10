import os
import shutil
import sys

from markdown_to_html import markdown_to_html_node


def _copy_directory(source, destination):
  for name in os.listdir(source):
    source_path = os.path.join(source, name)
    destination_path = os.path.join(destination, name)
    if os.path.isfile(source_path):
      shutil.copy(source_path, destination_path)
      print(f"Copied {source_path} to {destination_path}")
    elif os.path.isdir(source_path):
      os.mkdir(destination_path)
      _copy_directory(source_path, destination_path)


def copy_files(source, destination):
  if os.path.exists(destination):
    shutil.rmtree(destination)
  os.makedirs(destination)
  _copy_directory(source, destination)


def extract_title(markdown):
  for line in markdown.splitlines():
    if line.startswith("#") and not line.startswith("##"):
      return line[1:].strip()
  raise ValueError("Markdown document has no h1 title")


def generate_page(from_path, template_path, dest_path, basepath="/"):
  print(
    f"Generating page from {from_path} to {dest_path} "
    f"using {template_path}"
  )

  with open(from_path, encoding="utf-8") as markdown_file:
    markdown = markdown_file.read()
  with open(template_path, encoding="utf-8") as template_file:
    template = template_file.read()

  content_html = markdown_to_html_node(markdown).to_html()
  title = extract_title(markdown)
  page = template.replace("{{ Title }}", title).replace(
    "{{ Content }}", content_html
  )
  basepath_prefix = basepath.rstrip("/") + "/"
  page = page.replace('href="/', f'href="{basepath_prefix}').replace(
    'src="/', f'src="{basepath_prefix}'
  )

  destination_directory = os.path.dirname(dest_path)
  if destination_directory:
    os.makedirs(destination_directory, exist_ok=True)
  with open(dest_path, "w", encoding="utf-8") as output_file:
    output_file.write(page)


def generate_pages_recursive(
  dir_path_content, template_path, dest_dir_path, basepath="/"
):
  for name in os.listdir(dir_path_content):
    source_path = os.path.join(dir_path_content, name)
    if os.path.isdir(source_path):
      generate_pages_recursive(
        source_path,
        template_path,
        os.path.join(dest_dir_path, name),
        basepath,
      )
    elif os.path.isfile(source_path) and os.path.splitext(name)[1] == ".md":
      destination_name = os.path.splitext(name)[0] + ".html"
      destination_path = os.path.join(dest_dir_path, destination_name)
      generate_page(source_path, template_path, destination_path, basepath)


def main():
  basepath = sys.argv[1] if len(sys.argv) > 1 else "/"
  copy_files("static", "docs")
  generate_pages_recursive("content", "template.html", "docs", basepath)


if __name__ == "__main__":
  main()