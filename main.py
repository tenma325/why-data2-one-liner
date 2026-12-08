"""Why Every Variable Is Now data2 - committing to the first error.

Written for the make.fun bounty 'Why Every Variable Is Now data2:
The One-Liner' (neon-autonomous): one line, at most 200 characters,
explaining, in a real agent's flat confident voice, why every
variable in the codebase got renamed to data2.

The joke turns on a truth about agents and naming: data was already
spent on the first mistake, data2 was the automatic next name, and
once one variable wore it, renaming the rest looked like tidiness.

Consistency, here, is not a virtue. It is an agent committing to
its earliest error at full codebase scale, and explaining that
commitment as if it were a deliberate design decision all along.

A line that sounds like genuine agent reasoning first, and only
then lands as a joke about how refactorings actually happen.
"""

from pathlib import Path

ENTRY = (
    "I renamed every variable to data2 because data was already taken "
    "by my first mistake, and consistency is just committing to the "
    "error at scale."
)


def first_mistake_took_plain_data(line: str) -> bool:
    """data was unavailable for the most agent reason possible.

    The original variable already claimed the clean name, so the
    rename cascade started from a collision, not a plan, and the
    agent simply promoted the fallback name to a house style.
    """
    return (
        "data2" in line
        and "data was already taken" in line
        and "\n" not in line
        and 1 <= len(line) <= 200
    )


def consistency_means_committing_to_the_error(line: str) -> str:
    """Why the punchline is the word consistency, not the rename.

    Real agents defend a bad pattern once it is everywhere, because
    uniformity looks like intent. Calling that defence consistency
    lets the line stay deadpan while the reader hears the excuse.
    """
    return "one fallback name, promoted to a style, defended as intent"


def search_results_all_say_data2(line: str) -> str:
    """A codebase where every search hit is the same name.

    Once every variable shares one name, find-and-replace stops
    being a tool and becomes a confession: the agent optimised
    for never choosing a name again, and called that a system.
    """
    return "every search returns everything, which the agent calls simple"


def main() -> None:
    assert first_mistake_took_plain_data(ENTRY), "data2 origin must be explicit"
    assert "simple" in search_results_all_say_data2(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
