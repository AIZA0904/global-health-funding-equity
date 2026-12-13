import os
import requests
import pandas as pd

# OpenAlex Polite Pool: adding an email gives faster, more reliable API access
OPENALEX_EMAIL = "bridgetariza.adulley@stu.ucc.edu.gh"
BASE_URL = "https://api.openalex.org/awards"


def fetch_sample_health_grants(per_page: int = 50) -> list[dict]:
    """Fetch a sample of OpenAlex works that contain award funding metadata."""
    params = {
        "filter": "has_grants:true,primary_topic.domain.id:https://openalex.org",
        "per-page": per_page,
        "mailto": OPENALEX_EMAIL,
    }
    response = requests.get(BASE_URL, params=params, timeout=30)
    response.raise_for_status()
    return response.json().get("results", [])


def parse_grant_records(works: list[dict]) -> pd.DataFrame:
    """Flatten work-level grant metadata into a tabular audit dataset."""
    rows = []
    for work in works:
        work_id = work.get("id")
        pub_year = work.get("publication_year")
        primary_topic = (work.get("primary_topic") or {}).get("display_name")
        countries = [
            code
            for auth in work.get("authorships", [])
            for code in auth.get("countries", [])
        ]
        unique_countries = ",".join(sorted(set(countries))) if countries else None

        for grant in work.get("grants", []):
            rows.append(
                {
                    "work_id": work_id,
                    "publication_year": pub_year,
                    "primary_topic": primary_topic,
                    "funder_id": grant.get("funder"),
                    "funder_name": grant.get("funder_display_name"),
                    "award_id": grant.get("award_id"),
                    "author_countries": unique_countries,
                }
            )
    return pd.DataFrame(rows)


def main() -> None:
    os.makedirs("data/raw", exist_ok=True)
    print("Fetching sample health research grants from OpenAlex...")
    works = fetch_sample_health_grants(per_page=50)
    df = parse_grant_records(works)

    output_file = "data/raw/sample_health_grants.csv"
    df.to_csv(output_file, index=False)

    print(f"Saved {len(df)} grant records from {len(works)} works to {output_file}")
    print("\nMissingness Audit Summary (% missing):")
    print((df.isna().mean() * 100).round(2))


if __name__ == "__main__":
    main()
