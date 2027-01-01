from publication import Finding


def test(publication):
    if "modules/core" not in publication.folders:
        yield Finding("the folder `modules/core/` is missing")
    found = {name.split("/")[1]: name for name in publication.under("modules")}
    for name, file in sorted(found.items()):
        if name not in ("core", "extensions") and name != ".keep":
            yield Finding(f"`modules/` holds `{name}`, beside `core/` and `extensions/`", file)
