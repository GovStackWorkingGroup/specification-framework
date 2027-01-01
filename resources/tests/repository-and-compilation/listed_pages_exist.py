from publication import Finding


def test(publication):
    toc = publication.toc
    reported = set()
    for entry in toc.entries:
        if entry.is_folder and entry.section != "resources" and not entry.leaves_folder:
            message = f"the folder `{entry.value}` is listed outside `resources`"
            yield Finding(message, "toc.yml", entry.line)
        elif entry.is_page and not toc.exists(entry) and entry.path not in reported:
            reported.add(entry.path)
            if entry.is_folder:
                message = f"the folder `{entry.path}/` does not exist"
            else:
                message = publication.missing(entry.path)
            yield Finding(message, "toc.yml", entry.line)
