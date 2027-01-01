"""What each test has to find, by the folder of the test."""

from . import core, normative, publication
from .changes import BB, GUIDE, MET, NOT_MET, NOT_RUN, RA

CASES = core.CASES | normative.CASES | publication.CASES

__all__ = ["BB", "CASES", "GUIDE", "MET", "NOT_MET", "NOT_RUN", "RA"]
