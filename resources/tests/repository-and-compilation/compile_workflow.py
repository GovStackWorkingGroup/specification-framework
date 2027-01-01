from publication import Finding, YamlError

FILE = ".github/workflows/compile.yml"
COMPILER = "GovStackWorkingGroup/publications-compiler/.github/workflows/compile.yml"


def test(publication):
    try:
        data = publication.yaml(FILE)
    except YamlError as error:
        yield Finding(str(error), FILE, error.line)
        return
    data = data if isinstance(data, dict) else {}
    jobs = data.get("jobs")
    jobs = jobs.values() if isinstance(jobs, dict) else ()
    calls = [str(job.get("uses", "")).lower() for job in jobs if isinstance(job, dict)]
    if not any(call.startswith(f"{COMPILER}@".lower()) for call in calls):
        yield Finding(f"no job calls `{COMPILER}`", FILE)
    events = data.get("on")
    names = [events] if isinstance(events, str) else events
    if not isinstance(names, list | dict) or "pull_request" not in names:
        yield Finding("the workflow does not run on `pull_request`", FILE)
    release = events.get("release") if isinstance(events, dict) else None
    types = release.get("types") if isinstance(release, dict) else None
    if "published" not in (types if isinstance(types, list) else [types]):
        yield Finding("the workflow does not run on `release` with `types: [published]`", FILE)
