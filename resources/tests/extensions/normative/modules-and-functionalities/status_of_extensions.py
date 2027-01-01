from publication.classifiers import VALUES
from publication.yamlio import empty


def test(publication):
    specification = publication.specification
    for file in specification.extensions.values():
        status = file.get("status")
        if not empty(status) and status not in VALUES["status"]:
            message = f"`status` is `{status}`, not one of {', '.join(VALUES['status'])}"
            yield file.finding(message, "status")
