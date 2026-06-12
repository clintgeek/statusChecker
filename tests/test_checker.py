from unittest.mock import Mock, patch

import requests
from checker import Site, UrlResponse, check_sites, load_sites, parse_sites


@patch("checker.requests.get")
def test_check_sites_returns_list(mock_get):
    sites = [Site(name="Test", url="https://google.com")]
    fake_response = Mock()
    fake_response.status_code = 200
    fake_response.raise_for_status.return_value = None

    mock_get.return_value = fake_response

    results = check_sites(sites)
    print(f"results: {results}")

    assert len(results) == len(sites)
    assert isinstance(results[0], UrlResponse)
    assert results[0].name == sites[0].name


@patch("checker.requests.get")
def test_check_sites_returns_error(mock_get):
    mock_get.side_effect = requests.exceptions.ConnectionError(
        "Failed to connect")
    sites = [Site(name="Fail", url="http://me.me")]
    results = check_sites(sites)

    assert len(results) == len(sites)
    assert isinstance(results[0], UrlResponse)
    assert results[0].error_type == "ConnectionError: "


def test_parse_sites():
    sites: list = [
        {"name": "BadSite", "url": "https://whatever"},
        {"name": "BookGeek", "url": "https://bookgeek.clintgeek.com"},
    ]
    results = parse_sites(sites)
    assert len(results) == 2
    assert results[0].name == "BadSite"
    assert results[0].url == "https://whatever"
    assert results[1].name == "BookGeek"
    assert results[1].url == "https://bookgeek.clintgeek.com"


def test_load_sites():
    results = load_sites()

    assert isinstance(results, list)
    assert all(isinstance(item, Site) for item in results)
