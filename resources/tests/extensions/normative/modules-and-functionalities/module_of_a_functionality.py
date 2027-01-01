def test(publication):
    specification = publication.specification
    for file in specification.functionalities:
        conformance = file.get("conformance") or "CORE"
        extension = file.get("extension") or None
        folder = specification.module_of(file).removeprefix("modules/")
        name = folder.removeprefix("extensions/") if folder != "core" else None
        expected = "EXTENSION" if name else "CORE"
        if conformance != expected:
            message = f"`conformance` is `{conformance}`; in `modules/{folder}/` it is `{expected}`"
            yield file.finding(message, "conformance")
        if extension != name:
            found = f"`{extension}`" if extension else "missing"
            wanted = f"is `{name}`" if name else "has no value"
            message = f"`extension` is {found}; in `modules/{folder}/` it {wanted}"
            yield file.finding(message, "extension")
