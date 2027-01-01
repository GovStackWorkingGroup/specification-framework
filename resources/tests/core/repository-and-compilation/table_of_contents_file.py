from publication import Finding, NotRun, YamlError


def test(publication):
    if "toc.yml" not in publication.files:
        raise NotRun("`toc.yml` is missing")
    try:
        data = publication.yaml("toc.yml")
    except YamlError as error:
        yield Finding(str(error), "toc.yml", error.line)
        return
    if not isinstance(data, dict) or "toc" not in data:
        yield Finding("`toc.yml` has no `toc` key", "toc.yml", 1)
    elif not isinstance(data["toc"], dict):
        yield Finding("`toc` is not a map of sections", "toc.yml", data.line_of("toc"))
