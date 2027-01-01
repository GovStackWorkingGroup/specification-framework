def test(publication):
    specification = publication.specification
    seen = {}
    for file in specification.functionalities:
        title = file.get("title")
        if title and title in seen:
            yield file.finding(f"`{seen[title]}` has the title `{title}` too", "title")
        seen.setdefault(title, file.path)
