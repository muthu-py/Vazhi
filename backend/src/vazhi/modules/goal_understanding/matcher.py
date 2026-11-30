"""Match a submitted goal against M06's supported workflow catalogue."""

import re
import unicodedata

from vazhi.modules.goal_understanding.models import GoalStatus, GoalUnderstanding
from vazhi.modules.workflow_definition.public import WorkflowCatalogue

_ALIASES = {
    "gmail.send_email": (
        "send email",
        "send an email",
        "write an email",
        "மின்னஞ்சல் அனுப்பு",
        "ईमेल भेजो",
        "ईमेल भेजना",
        "mail anuppu",
        "email anuppu",
        "email bhejo",
    ),
    "maps.public_transport": (
        "public transport",
        "bus route",
        "directions by bus",
        "பொது போக்குவரத்து வழி",
        "बस से जाना",
        "bus la poganum",
        "bus se jaana",
    ),
}
_DESTINATION_PATTERNS = (
    r"\b(?:to|towards)\s+(.+)$",
    r"\b(?:destination|place|city)\s+(?:is\s+)?(.+)$",
    r"(?:இலக்கு|செல்லும் இடம்)\s+(.+)$",
    r"(?:गंतव्य|मंज़िल|स्थान)\s+(.+)$",
    r"(.+?)க்கு$",
    r"(.+?)\s+तक$",
    r"([\w]+?)\s+ku$",
)
_ALTERNATE_DESTINATIONS = re.compile(r"\s+(?:or|and|या|और|அல்லது|மற்றும்|ya|aur)\s+", re.I)


def understand_goal(text: str, catalogue: WorkflowCatalogue) -> GoalUnderstanding:
    normalized = _normalize(text)
    if not normalized:
        return GoalUnderstanding(GoalStatus.CLARIFICATION_REQUIRED)

    aliases_by_workflow = {
        workflow_id: tuple(alias for alias in aliases if _contains_phrase(normalized, alias))
        for workflow_id, aliases in _ALIASES.items()
    }
    matched_ids = {workflow_id for workflow_id, aliases in aliases_by_workflow.items() if aliases}
    if len(matched_ids) > 1:
        return GoalUnderstanding(GoalStatus.AMBIGUOUS)
    if not matched_ids:
        return GoalUnderstanding(GoalStatus.UNSUPPORTED)

    workflow_id = next(iter(matched_ids))
    summary = next(
        (item for item in catalogue.list_supported_workflows() if item.workflow_id == workflow_id),
        None,
    )
    if summary is None:
        return GoalUnderstanding(GoalStatus.UNSUPPORTED)

    remainder = _remove_aliases(text, aliases_by_workflow[workflow_id])
    parameters: list[tuple[str, str]] = []
    missing: list[str] = []
    for name in summary.supported_parameters:
        values = _extract_destination(remainder) if name == "destination" else ()
        if len(values) > 1:
            return GoalUnderstanding(GoalStatus.AMBIGUOUS, workflow_id)
        if values:
            parameters.append((name, values[0]))
        else:
            missing.append(name)

    return GoalUnderstanding(
        GoalStatus.CLARIFICATION_REQUIRED if missing else GoalStatus.MATCHED,
        workflow_id,
        tuple(parameters),
        tuple(missing),
    )


def _normalize(text: str) -> str:
    normalized = unicodedata.normalize("NFKC", text).casefold()
    return " ".join(_keep_letters_numbers_and_marks(normalized).split())


def _contains_phrase(text: str, phrase: str) -> bool:
    return f" {_normalize(phrase)} " in f" {text} "


def _remove_aliases(text: str, aliases: tuple[str, ...]) -> str:
    remainder = unicodedata.normalize("NFKC", text)
    for alias in aliases:
        pattern = r"(?<!\w)" + r"\s+".join(re.escape(part) for part in alias.split()) + r"(?!\w)"
        remainder = re.sub(pattern, " ", remainder, flags=re.IGNORECASE)
    return " ".join(_keep_letters_numbers_and_marks(remainder).split())


def _extract_destination(text: str) -> tuple[str, ...]:
    values: set[str] = set()
    for pattern in _DESTINATION_PATTERNS:
        match = re.search(pattern, text, flags=re.IGNORECASE)
        if match:
            values.update(
                value.strip()
                for value in _ALTERNATE_DESTINATIONS.split(match.group(1))
                if value.strip()
            )
    return tuple(sorted(values))


def _keep_letters_numbers_and_marks(text: str) -> str:
    return "".join(
        character
        if character.isspace() or unicodedata.category(character)[0] in {"L", "M", "N"}
        else " "
        for character in text
    )
