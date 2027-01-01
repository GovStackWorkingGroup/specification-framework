from publication import Finding
from publication.people import who
from publication.yamlio import YList, empty

ROLES = ("Author", "Editor", "Contributor", "Reviewer")


def test(publication):
    for author in publication.authors:
        roles = author.get("roles")
        if empty(roles):
            continue  # another requirement asks for them
        values = roles if isinstance(roles, YList) else []
        wrong = [str(role) for role in values if role not in ROLES]
        if not values or wrong:
            found = ", ".join(wrong) or roles
            message = f"{who(author)} has the roles `{found}`; use a list of {', '.join(ROLES)}"
            yield Finding(message, "authors.yml", author.line_of("roles"))
