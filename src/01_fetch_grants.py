import os
import requests
import pandas as pd

# 1. Tell Python to knock on OpenAlex's new "Awards" data door
URL = "https://api.openalex.org/awards"

# 2. Ask for 50 grants in Health Sciences (Domain 4) using your email
params = {
    "filter": "primary_topic.domain.id:4",
    "per-page": 50,
    "mailto": "bridgetariza.adulley@stu.ucc.edu.gh",
}

print("Connecting to OpenAlex Awards database...")
response = requests.get(URL, params=params, timeout=30)
response.raise_for_status()

# 3. Unpack the 50 grants OpenAlex sent back
awards = response.json().get("results", [])

# 4. Pull out the exact economic & equity details we care about into a table
rows = []
for award in awards:
    funder = award.get("funder") or {}
    topic = award.get("primary_topic") or {}
    rows.append({
        "award_id": award.get("id"),
        "title": award.get("display_name"),
        "start_year": award.get("start_year"),
        "amount": award.get("amount"),
        "currency": award.get("currency"),
        "funder_name": funder.get("display_name"),
        "funder_country": funder.get("country_code"),
        "health_topic": topic.get("display_name"),
        "papers_funded": award.get("funded_outputs_count"),
    })

df = pd.DataFrame(rows)

# 5. Save the table and print a simple health check of the data
os.makedirs("data/raw", exist_ok=True)
df.to_csv("data/raw/sample_health_awards.csv", index=False)

print(f"\nSuccess! Downloaded {len(df)} real health research grants.\n")
print("--- Data Quality Check (% of grants missing each piece of info) ---")
print((df.isna().mean() * 100).round(1))
print("\n--- Preview of the First 5 Grants ---")
print(df[["start_year", "funder_name", "amount", "currency", "health_topic"]].head())
