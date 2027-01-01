def test(publication):
    specification = publication.specification
    for folder, file in specification.extensions.items():
        found = file.get("id")
        if found is not None and found != folder:
            message = f"the `id` is `{found}`, and the folder is `{folder}`; correct the wrong one"
            yield file.finding(message, "id")
