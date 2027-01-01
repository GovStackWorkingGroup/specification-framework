from publication import Finding, NotRun, YamlError


def test(publication):
    if "metadata.yml" not in publication.files:
        raise NotRun("`metadata.yml` is missing")
    try:
        data = publication.yaml("metadata.yml")
    except YamlError as error:
        yield Finding(str(error), "metadata.yml", error.line)
        return
    if not isinstance(data, dict):
        yield Finding("`metadata.yml` is not a map", "metadata.yml", 1)
