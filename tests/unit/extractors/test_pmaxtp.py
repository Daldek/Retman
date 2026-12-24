"""Which commands ask for PMAXTP, refused in code instead of planned (ADR-035)."""

import pytest

from retman.eval.dataset import DEFAULT_COMMANDS, load_commands
from retman.extractors.pmaxtp import asks_for_pmaxtp


@pytest.mark.parametrize(
    "command",
    [
        "Pobierz PMAXTP dla punktu 52.23 21.01 metodą POT i zapisz komórkę.",
        "pmaxtp 500000 600000 amp",
        "PMAX-TP dla Krakowa",
        "Daj mi opady maksymalne AMP dla 51.10, 17.03, tylko do pliku",
        "Pobierz opady maksymalne prawdopodobne metodą POT, zapisz w magazynie.",
        "maksima opadów metodą AMP dla 50.06, 19.94",
        "Jaki opad o prawdopodobieństwie 1% w punkcie 52.23 21.01, 15 minut?",
        "Odczytaj komórkę 751/317.",
        "Odczytaj komórkę o indeksach 751 i 317 z magazynu, POT.",
        "odczytaj kommórkę 640/355 z magazynu, metoda amp",
        "ind_x 751 ind_y 317 amp offline",
        "Jakie komórki PMAXTP są zapisane w magazynie IMGW?",
    ],
)
def test_a_request_for_the_atlas_or_its_cells_is_recognised(command: str) -> None:
    assert asks_for_pmaxtp(command)


@pytest.mark.parametrize(
    "command",
    [
        "Pobierz maksymalne opady dobowe ze stacji Poznań z lat 2000-2020",
        "Hietogram opadu maksymalnego 50 mm w 90 min",
        "Hydrogram dla deszczu o prawdopodobieństwie 1%, 50 mm w 2 h",
        "Wytnij NMT, komórka 5 m, dla arkusza N-34-130-D-d-2-4",
    ],
)
def test_station_maxima_and_given_depths_stay_with_the_model(command: str) -> None:
    assert not asks_for_pmaxtp(command)


def test_no_command_of_the_evaluation_set_is_taken_for_it() -> None:
    commands = load_commands(DEFAULT_COMMANDS)

    assert [c.id for c in commands if asks_for_pmaxtp(c.command)] == []
