import pytest

from vazhi.modules.goal_understanding.public import GoalStatus, understand_goal
from vazhi.modules.workflow_definition.public import load_workflow_catalogue


@pytest.fixture
def catalogue():
    return load_workflow_catalogue()


@pytest.mark.parametrize(
    ("text", "workflow_id"),
    [
        ("Please send an email", "gmail.send_email"),
        ("மின்னஞ்சல் அனுப்பு", "gmail.send_email"),
        ("ईमेल भेजो", "gmail.send_email"),
        ("mail anuppu", "gmail.send_email"),
        ("email bhejo", "gmail.send_email"),
        ("I need a bus route", "maps.public_transport"),
        ("பொது போக்குவரத்து வழி", "maps.public_transport"),
        ("बस से जाना", "maps.public_transport"),
        ("bus la poganum", "maps.public_transport"),
        ("bus se jaana", "maps.public_transport"),
    ],
)
def test_matches_supported_multilingual_goal_aliases(catalogue, text, workflow_id) -> None:
    result = understand_goal(text, catalogue)

    assert result.status is (
        GoalStatus.CLARIFICATION_REQUIRED
        if workflow_id == "maps.public_transport"
        else GoalStatus.MATCHED
    )
    assert result.workflow_id == workflow_id


def test_extracts_only_declared_parameter_values(catalogue) -> None:
    maps = understand_goal("public transport to Chennai", catalogue)
    email = understand_goal("send an email to Alice", catalogue)

    assert maps.status is GoalStatus.MATCHED
    assert maps.parameters == (("destination", "Chennai"),)
    assert email.status is GoalStatus.MATCHED
    assert email.parameters == ()


@pytest.mark.parametrize(
    ("text", "destination"),
    [
        ("பொது போக்குவரத்து வழி சென்னைக்கு", "சென்னை"),
        ("दिल्ली तक बस से जाना", "दिल्ली"),
        ("Chennai ku bus la poganum", "Chennai"),
    ],
)
def test_extracts_explicit_destinations_in_supported_scripts(
    catalogue, text: str, destination: str
) -> None:
    result = understand_goal(text, catalogue)

    assert result.status is GoalStatus.MATCHED
    assert result.parameters == (("destination", destination),)


def test_requests_clarification_for_missing_parameter(catalogue) -> None:
    result = understand_goal("bus route", catalogue)

    assert result.status is GoalStatus.CLARIFICATION_REQUIRED
    assert result.workflow_id == "maps.public_transport"
    assert result.missing_parameters == ("destination",)


def test_does_not_guess_between_two_destination_values(catalogue) -> None:
    result = understand_goal("public transport to Chennai or Delhi", catalogue)

    assert result.status is GoalStatus.AMBIGUOUS
    assert result.workflow_id == "maps.public_transport"


def test_does_not_choose_between_two_goals(catalogue) -> None:
    result = understand_goal("send email and bus route", catalogue)

    assert result.status is GoalStatus.AMBIGUOUS
    assert result.workflow_id is None


def test_reports_unsupported_and_empty_input(catalogue) -> None:
    assert understand_goal("open my photo library", catalogue).status is GoalStatus.UNSUPPORTED
    assert understand_goal("  ", catalogue).status is GoalStatus.CLARIFICATION_REQUIRED


def test_normalizes_unicode_width_and_punctuation(catalogue) -> None:
    result = understand_goal("ＳＥＮＤ! AN EMAIL", catalogue)

    assert result.status is GoalStatus.MATCHED
    assert result.workflow_id == "gmail.send_email"
