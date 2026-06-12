from checker import UrlResponse, check_all_sites, check_matching_sites
from fastapi import FastAPI

app = FastAPI()


@app.get("/status")
def get_status() -> list[UrlResponse]:
    return check_all_sites()


@app.get("/status/{site}")
def get_site_status(site: str) -> list[UrlResponse]:
    return check_matching_sites(site)
