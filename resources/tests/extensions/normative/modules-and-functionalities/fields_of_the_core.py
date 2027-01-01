def test(publication):
    specification = publication.specification
    core = specification.introductions.get("modules/core")
    for key in core.front_matter if core else ():
        # Another requirement covers `type`, in the introduction of any module.
        if key not in ("title", "description", "type"):
            yield core.finding(f"the core is not declared, and has no `{key}`", key)
