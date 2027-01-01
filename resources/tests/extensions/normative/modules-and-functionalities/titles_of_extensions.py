def test(publication):
    specification = publication.specification
    seen = {}
    for folder, file in specification.extensions.items():
        title = file.get("title")
        if title and title in seen:
            message = f"the extensions `{seen[title]}` and `{folder}` have the title `{title}`"
            yield file.finding(message, "title")
        seen.setdefault(title, folder)
