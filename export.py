"""Export generated posts as a markdown file."""

TITLES = (
    ("full", "Full listing"),
    ("whatsapp", "WhatsApp message"),
    ("instagram", "Instagram caption"),
)


def export_markdown(posts, path):
    """Write the posts to ``path`` as markdown and return the path."""
    lines = ["# ListingWriter posts", ""]
    for task, title in TITLES:
        lines.extend([f"## {title}", "", posts.get(task, ""), ""])
    with open(path, "w", encoding="utf-8") as file:
        file.write("\n".join(lines).rstrip() + "\n")
    return path
