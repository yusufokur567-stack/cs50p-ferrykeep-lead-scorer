import argparse
import csv
import json
from pathlib import Path
from urllib.parse import urlparse


def main():
    parser = argparse.ArgumentParser(description="Score e-commerce leads for outreach.")
    parser.add_argument("input_csv", help="Path to input CSV file")
    parser.add_argument("-o", "--output", default="scored_leads.json", help="Output JSON path")
    args = parser.parse_args()

    leads = load_leads_csv(args.input_csv)
    results = []

    for row in leads:
        domain = normalize_domain(row.get("url", ""))
        signal = classify_lead_signal(
            category=row.get("category", ""),
            email=row.get("email", ""),
            country=row.get("country", ""),
        )
        score, tier = score_outreach_priority(domain, signal)
        results.append(
            {
                "domain": domain,
                "signal": signal,
                "score": score,
                "tier": tier,
            }
        )

    save_results_json(results, args.output)
    print(f"Processed {len(results)} leads -> {args.output}")


def normalize_domain(url: str) -> str:
    if not url or not isinstance(url, str):
        return ""
    raw = url.strip().lower()
    if "://" not in raw:
        raw = f"https://{raw}"
    parsed = urlparse(raw)
    host = parsed.netloc or parsed.path.split("/")[0]
    if ":" in host:
        host = host.split(":", 1)[0]
    if host.startswith("www."):
        host = host[4:]
    return host.strip(".")


def classify_lead_signal(category: str, email: str, country: str) -> str:
    cat = (category or "").strip().lower()
    mail = (email or "").strip().lower()
    region = (country or "").strip().upper()

    has_valid_email = "@" in mail and "." in mail.split("@")[-1]
    target_markets = {"US", "CA", "GB", "UK", "DE"}
    high_fit_categories = {"fashion", "apparel", "beauty", "home", "electronics", "jewelry"}

    if has_valid_email and cat in high_fit_categories and region in target_markets:
        return "high_fit"
    if has_valid_email or cat in high_fit_categories:
        return "medium_fit"
    return "low_fit"


def score_outreach_priority(domain: str, signal: str) -> tuple[int, str]:
    score = 0
    if domain and "." in domain:
        score += 30
    else:
        return 0, "low"

    signal_scores = {
        "high_fit": 55,
        "medium_fit": 30,
        "low_fit": 10,
    }
    score += signal_scores.get(signal, 0)

    if domain.endswith((".com", ".co.uk", ".de", ".ca")):
        score += 15
    elif domain.endswith(".shop"):
        score += 10

    score = min(score, 100)
    if score >= 80:
        tier = "high"
    elif score >= 50:
        tier = "medium"
    else:
        tier = "low"

    return score, tier


def load_leads_csv(path: str) -> list[dict]:
    with Path(path).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def save_results_json(results: list[dict], path: str) -> None:
    with Path(path).open("w", encoding="utf-8") as handle:
        json.dump(results, handle, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
