from publication import Finding

FILES = ["purpose.md", "scope.md", "technical_overview.md"]


def test(publication):
    toc = publication.toc
    listed = [entry.value for entry in toc.pages if entry.section == "introduction"]
    line = toc.sections.line_of("introduction")
    for name in FILES:
        if name not in listed:
            yield Finding(f"the introduction does not list `{name}`", "toc.yml", line)
    found = [name for name in listed if name in FILES]
    if found != sorted(found, key=FILES.index):
        message = f"the introduction lists {', '.join(found)}; the order is {', '.join(FILES)}"
        yield Finding(message, "toc.yml", line)
