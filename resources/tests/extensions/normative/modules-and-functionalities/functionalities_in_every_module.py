from publication import Finding


def test(publication):
    specification = publication.specification
    with_one = {specification.module_of(file) for file in specification.functionalities}
    for module in specification.modules:
        if module not in with_one:
            yield Finding(f"the module `{module}/` has no functionality", module)
