"""The values of each classifier (*Requirements*, *Classifiers*)."""

VALUES = {
    "status": ("DRAFT", "CANDIDATE", "ACCEPTED", "WITHDRAWN", "PUBLISHED", "DEPRECATED"),
    "level": ("REQUIRED", "RECOMMENDED", "OPTION"),
    "observability": ("OBSERVABLE", "AUDITABLE"),
    "mutability": ("IMMUTABLE", "EXTENSIBLE", "REPLACEABLE", "INAPPLICABLE"),
    "interaction": (
        *("SERVICE_API", "CONSUMED_API", "PROTOCOL", "EVENT"),
        *("USER_INTERFACE", "DEVICE", "FILE", "INTERNAL"),
    ),
}
