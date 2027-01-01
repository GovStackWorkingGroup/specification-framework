from publication.yamlio import empty


def test(publication):
    specification = publication.specification
    for item in specification.requirements:
        if item.get("observability") == "AUDITABLE" and empty(item.get("documentation")):
            message = "`documentation` does not list the evidence a vendor produces for an audit"
            yield item.finding(message, "documentation")
