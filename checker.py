import json
import time
from dataclasses import dataclass

import requests


@dataclass
class Site:
    name: str = ""
    url: str = ""


@dataclass
class UrlResponse:
    name: str = ""
    url: str = ""
    status_code: int | None = None
    error_type: str = ""
    error: str = ""
    elapsed_ms: int = 0


def print_response(response: UrlResponse) -> None:
    status_text = "ERROR" if response.error else "SUCCESS"
    print("--------------------------")
    print(f"{response.name}: {status_text}")
    print(f"URL: {response.url} ({response.elapsed_ms} ms)")
    print(f"Status Code: {response.status_code}")
    if response.error:
        print(f"{response.error_type}: {response.error}")


def print_results(results: list[UrlResponse]) -> None:
    for result in results:
        print_response(result)
    print("--------------------------")


def parse_sites(data: list) -> list[Site]:
    result = []

    for site in data:
        result.append(Site(name=site["name"], url=site["url"]))

    return result


def load_sites() -> list[Site]:
    with open("sites.json", "r") as file:
        data = json.load(file)
        sites = parse_sites(data["domains"])
        return sites


def filter_sites(sites: list[Site], site_identifier: str) -> list[Site]:
    return [
        site
        for site in sites
        if site.name == site_identifier or site.url == site_identifier
    ]


def check_sites(sites: list[Site]) -> list[UrlResponse]:
    responses_list: list[UrlResponse] = []
    for site in sites:
        result = UrlResponse(url=site.url, name=site.name)
        start_time = time.perf_counter()
        try:
            response = requests.get(site.url, timeout=5)
            response.raise_for_status()
            result.status_code = response.status_code
        except requests.exceptions.RequestException as err:
            result.error_type = f"{type(err).__name__}: "
            result.error = f"{err}"
            if err.response is not None:
                result.status_code = err.response.status_code
        end_time = time.perf_counter()
        elapsed_sec = end_time - start_time
        result.elapsed_ms = int(elapsed_sec * 1000)
        responses_list.append(result)
    return responses_list


def check_all_sites() -> list[UrlResponse]:
    return check_sites(load_sites())


def check_matching_sites(site_identifier: str) -> list[UrlResponse]:
    return check_sites(filter_sites(load_sites(), site_identifier))


if __name__ == "__main__":
    print_results(check_all_sites())
