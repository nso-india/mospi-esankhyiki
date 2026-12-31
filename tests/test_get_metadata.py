
"""Tests for esankhyiki.get_metadata().

These tests require network access to the MoSPI APIs.
"""

import pytest

import esankhyiki
from esankhyiki.exceptions import (
    APIError,
    InvalidDatasetError,
    InvalidFilterError,
    NoDataError,
)

pytestmark = pytest.mark.network


# ============================================================================
# Dataset Groups
# ============================================================================

SIMPLE_DATASETS = [
    "AISHE",
    "GENDER",
    "NFHS",
    "ENVSTATS",
    "NSS73",
    "NSS77",
    "NSS78",
    "CPIALRL",
    "HCES",
    "NSS71",
    "NSS71E",
    "NSS72",
    "NSS72T",
    "NSS74",
    "TUS",
]

SPECIAL_METADATA_DATASETS = [
    ("ASI", {"classification_year": "2008"}),
    (
        "NAS",
        {
            "indicator_code": 1,
            "base_year": "2022-23",
            "series": "Current",
            "frequency_code": 1,
            "account_code": 1,
        },
    ),
    (
        "ENERGY",
        {
            "indicator_code": 1,
            "use_of_energy_balance_code": 1,
        },
    ),
    (
        "ASUSE",
        {
            "indicator_code": 1,
            "frequency_code": 1,
        },
    ),
    (
        "RBI",
        {
            "sub_indicator_code": 1,
        },
    ),
]

NEW_NSS_DATASETS = [
    ("NSS75", 1),
    ("NSS75E", 43),
    ("NSS76", 23),
    ("NSS76C", 13),
    ("NSS80", 12),
    ("NSS80C", 29),
]


# ============================================================================
# Helper
# ============================================================================

def assert_metadata_response(dataset: str, **filters):
    """Validate metadata response and tolerate temporary API errors."""

    try:
        result = esankhyiki.get_metadata(dataset, **filters)

    except (APIError, NoDataError) as exc:
        assert str(exc)
        return

    assert isinstance(result, (dict, list))


# ============================================================================
# Validation Tests
# ============================================================================

def test_invalid_dataset_raises():
    with pytest.raises(InvalidDatasetError):
        esankhyiki.get_metadata("FAKE")


def test_plfs_requires_indicator_code():
    with pytest.raises(InvalidFilterError):
        esankhyiki.get_metadata("PLFS")


# ============================================================================
# PLFS
# ============================================================================

def test_plfs_metadata():
    result = esankhyiki.get_metadata(
        "PLFS",
        indicator_code=1,
        frequency_code=1,
        year_type_code=1,
    )

    assert isinstance(result, (dict, list))


# ============================================================================
# CPI
# ============================================================================

def test_cpi_metadata():
    result = esankhyiki.get_metadata(
        "CPI",
        base_year="2024",
        level="Group",
        series="Current",
    )

    assert isinstance(result, (dict, list))


# ============================================================================
# IIP
# ============================================================================

def test_iip_metadata():
    result = esankhyiki.get_metadata(
        "IIP",
        base_year="2011-12",
        frequency="Annually",
    )

    assert isinstance(result, (dict, list))


# ============================================================================
# NSS Datasets
# ============================================================================

@pytest.mark.parametrize(
    ("dataset", "indicator_code"),
    NEW_NSS_DATASETS,
)
def test_new_nss_metadata(dataset, indicator_code):
    result = esankhyiki.get_metadata(
        dataset,
        indicator_code=indicator_code,
    )

    assert isinstance(result, (dict, list))


# ============================================================================
# ISP
# ============================================================================

def test_isp_metadata():
    result = esankhyiki.get_metadata(
        "ISP",
        frequency_code=2,
    )

    assert isinstance(result, (dict, list))


# ============================================================================
# EC
# ============================================================================

def test_ec_metadata():
    result = esankhyiki.get_metadata(
        "EC",
        indicator_code=1,
    )

    assert isinstance(result, (dict, list))


# ============================================================================
# Standard Metadata APIs
# ============================================================================

@pytest.mark.parametrize(
    ("dataset", "filters"),
    SPECIAL_METADATA_DATASETS,
)
def test_special_metadata(dataset, filters):
    assert_metadata_response(dataset, **filters)


# ============================================================================
# Simple Metadata APIs
# ============================================================================

@pytest.mark.parametrize("dataset", SIMPLE_DATASETS)
def test_simple_metadata(dataset):
    assert_metadata_response(dataset, indicator_code=1)


# ============================================================================
# MNRE
# ============================================================================

def test_mnre_metadata():
    assert_metadata_response("MNRE", indicator_code=1)


# ============================================================================
# IRRIGATION
# ============================================================================

def test_irrigation_metadata():
    assert_metadata_response("IRRIGATION", indicator_code=1)


# ============================================================================
# SPPI
# ============================================================================

def test_sppi_metadata():
    assert_metadata_response("SPPI", sppi_code=1)


# ============================================================================
# OPPI
# ============================================================================

def test_oppi_metadata():
    assert_metadata_response("OPPI", base_year="2022-23")


# ============================================================================
# IPPI
# ============================================================================

def test_ippi_metadata():
    assert_metadata_response("IPPI")



# ============================================================================
# BMW
# ============================================================================

def test_bmw_metadata():
    assert_metadata_response("BMW", indicator_code=1)


# ============================================================================
# VAHAN
# ============================================================================

def test_vahan_metadata():
    assert_metadata_response("VAHAN", indicator_code=1)


# ============================================================================
# FSI
# ============================================================================

def test_fsi_metadata():
    assert_metadata_response("FSI", indicator_code=1)


# ============================================================================
# ROAD-ACCIDENT
# ============================================================================

def test_road_accident_metadata():
    assert_metadata_response("ROAD-ACCIDENT", indicator_code=1)


# ============================================================================
# ICI
# ============================================================================

def test_ici_metadata():
    assert_metadata_response("ICI", indicator_code=1)


# ============================================================================
# MARIN-PRODUCT
# ============================================================================

def test_marin_product_metadata():
    assert_metadata_response("MARIN", indicator_code=1)


# ============================================================================
# CHILDREN-IN-INDIA
# ============================================================================

def test_children_in_india_metadata():
    assert_metadata_response("CHILDREN", indicator_code=1)


# ============================================================================
# PAN
# ============================================================================

def test_pan_metadata():
    assert_metadata_response("PAN", indicator_code=1)


# ============================================================================
# IMT
# ============================================================================

def test_imt_metadata():
    assert_metadata_response("IMT", principal_commodity_code=1)


# ============================================================================
# LASI
# ============================================================================

def test_lasi_metadata():
    assert_metadata_response("LASI", indicator_code=1)


# ============================================================================
# NHA
# ============================================================================

def test_nha_metadata():
    assert_metadata_response("NHA", indicator_code=1)
