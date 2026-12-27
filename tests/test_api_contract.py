import pytest

import esankhyiki
from esankhyiki.exceptions import APIError, InvalidDatasetError, InvalidFilterError, NoDataError


def test_get_indicators_invalid_dataset_raises():
    with pytest.raises(InvalidDatasetError):
        esankhyiki.get_indicators("INVALID_DATASET")


def test_get_metadata_missing_required_indicator_raises():
    with pytest.raises(InvalidFilterError):
        esankhyiki.get_metadata("PLFS")


def test_get_metadata_invalid_integer_filter_raises():
    with pytest.raises(InvalidFilterError):
        esankhyiki.get_metadata("PLFS", indicator_code="bad")


def test_api_errors_raise_for_dict_format(monkeypatch):
    def fake_get_data(dataset_name, params):
        return {"error": "upstream failed", "troubleshooting": "bad gateway"}

    monkeypatch.setattr(esankhyiki, "_client", type("StubClient", (), {"get_data": staticmethod(fake_get_data)})())

    with pytest.raises(APIError, match="upstream failed"):
        esankhyiki.get_data(
            "PLFS",
            {
                "indicator_code": 1,
                "frequency_code": 1,
                "year_type_code": 1,
                "year": "2023-24",
                "state_code": 99,
                "gender_code": 3,
                "age_code": 1,
                "sector_code": 3,
            },
            format="dict",
        )


def test_no_data_raises_for_dataframe_format(monkeypatch):
    def fake_get_data(dataset_name, params):
        return {
            "data": [],
            "msg": "No Data Found",
            "statusCode": True,
            "troubleshooting": "No rows matched.",
            "suggestion": "Try broader filters.",
        }

    monkeypatch.setattr(esankhyiki, "_client", type("StubClient", (), {"get_data": staticmethod(fake_get_data)})())

    with pytest.raises(NoDataError, match="No Data Found"):
        esankhyiki.get_data(
            "PLFS",
            {
                "indicator_code": 1,
                "frequency_code": 1,
                "year_type_code": 1,
                "year": "2023-24",
                "state_code": 99,
                "gender_code": 3,
                "age_code": 1,
                "sector_code": 3,
            },
            format="df",
        )


@pytest.mark.parametrize("fmt", ["dict", "df", "csv"])
def test_wpi_ambiguous_dimensions_warn_without_discarding_rows(monkeypatch, fmt):
    import csv
    import io

    rows = [
        {"base_year": "1993-94", "year": "2010", "month": "January",
         "major_group": "FUEL POWER LIGHT & LUBRICANTS", "group": None,
         "sub_group": None, "sub_sub_group": None, "item": None, "index_value": v}
        for v in ("355.5", "285.7", "430.7", "281.9")
    ]
    monkeypatch.setattr(esankhyiki._client, "get_data", lambda *args: {"data": rows})
    with pytest.warns(UserWarning, match="WPI.*index_value") as caught:
        result = esankhyiki.get_data("WPI", {"base_year": "1993-94"}, format=fmt)
    assert len(caught) == 1
    if fmt == "df":
        result = result.to_dict("records")
    elif fmt == "csv":
        result = list(csv.DictReader(io.StringIO(result)))
    assert [str(row["index_value"]) for row in result] == ["355.5", "285.7", "430.7", "281.9"]


def test_wpi_distinct_items_months_and_repeats_are_unambiguous(monkeypatch):
    import warnings

    item = {"month": "January", "item": "Coal", "index_value": "120.0"}
    rows = [item, dict(item), dict(item, index_value="120"),
            dict(item, item="Oil", index_value="130"),
            dict(item, month="February", index_value="125")]
    monkeypatch.setattr(esankhyiki._client, "get_data", lambda *args: {"data": rows})
    with warnings.catch_warnings():
        warnings.simplefilter("error", UserWarning)
        assert esankhyiki.get_data("WPI", {"base_year": "2011-12"}) == rows
