from publication import Finding


def test(publication):
    listed = {entry.section for entry in publication.toc.pages}
    for body in ("modules", "requirements"):
        if {"chapters", body} <= listed:
            message = f"`toc.yml` lists files of both `chapters/` and `{body}/`; keep one"
            yield Finding(message, "toc.yml")
