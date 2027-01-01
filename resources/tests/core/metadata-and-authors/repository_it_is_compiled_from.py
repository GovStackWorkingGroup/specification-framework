from publication import Finding, NotRun
from publication.urls import is_https


def test(publication):
    if publication.name is None:
        raise NotRun("the repository the publication is in is not known; give it to the tests")
    repository = publication.metadata.get("repository")
    if not is_https(repository):
        raise NotRun("`repository` is not an absolute https URL")
    expected = f"https://github.com/{publication.name}"
    if repository.rstrip("/").removesuffix(".git").lower() != expected.lower():
        message = f"`repository` is `{repository}`, but this repository is `{expected}`"
        yield Finding(message, "metadata.yml", publication.metadata.line_of("repository"))
