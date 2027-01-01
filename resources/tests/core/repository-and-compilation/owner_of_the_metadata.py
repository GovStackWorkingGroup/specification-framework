from publication import Finding

FILE = ".github/CODEOWNERS"
OWNER = "@GovStackWorkingGroup/editorial-committee"
MATCHING = {"/metadata.yml", "metadata.yml", "*", "/*", "*.yml", "/*.yml", "**", "/**"}


def test(publication):
    if FILE not in publication.files:
        yield Finding(publication.missing(FILE), FILE)
        return
    try:
        text = publication.read(FILE)
    except UnicodeDecodeError:
        yield Finding(f"`{FILE}` is not valid UTF-8", FILE)
        return
    owners, line = [], None
    # The last pattern that matches a file decides its owners.
    for number, content in enumerate(text.split("\n"), 1):
        words = content.partition("#")[0].split()
        if words and words[0] in MATCHING:
            owners, line = [word.lower() for word in words[1:]], number
    if OWNER.lower() not in owners:
        yield Finding(f"`{OWNER}` does not own `/metadata.yml`", FILE, line)
