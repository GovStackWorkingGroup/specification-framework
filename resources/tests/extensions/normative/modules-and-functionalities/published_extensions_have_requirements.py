from publication.specification import status_of


def test(publication):
    specification = publication.specification
    published = {
        specification.module_of(item.file)
        for item in specification.requirements
        if status_of(item) == "PUBLISHED"
    }
    for name, file in specification.extensions.items():
        if status_of(file) == "PUBLISHED" and f"modules/extensions/{name}" not in published:
            yield file.finding("the extension is published, and no requirement in it is", "status")
