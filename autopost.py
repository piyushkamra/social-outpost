"""Publish due, approved posts from posts.csv to a Facebook Page and Instagram.
Runs as a dry run unless --live is given."""
import csv, os, sys, time
from datetime import datetime
from zoneinfo import ZoneInfo
import requests
API = "https://graph.facebook.com/v27.0"
CSV_FILE = "posts.csv"
IST = ZoneInfo("Asia/Kolkata")
def call(method, path, **kw):
    headers = {"Authorization": f"Bearer {os.environ['PAGE_ACCESS_TOKEN']}"}
    r = requests.request(method, f"{API}/{path}", headers=headers, timeout=60, **kw)
    body = r.json()
    if "error" in body: raise RuntimeError(body["error"].get("message", "Unknown API error"))
    return body
def post_facebook(row):
    data = {"url": row["image_url"], "caption": row["caption"]}
    return call("POST", f"{os.environ['FB_PAGE_ID']}/photos", data=data)["id"]
def post_instagram(row):
    ig = os.environ["IG_USER_ID"]
    data = {"image_url": row["image_url"], "caption": row["caption"]}
    box = call("POST", f"{ig}/media", data=data)["id"]
    for _ in range(30):
        state = call("GET", box, params={"fields": "status_code"})["status_code"]
        if state == "FINISHED": return call("POST", f"{ig}/media_publish", data={"creation_id": box})["id"]
        if state in ("ERROR", "EXPIRED"): break
        time.sleep(5)
    raise RuntimeError("Instagram could not process the image")
PLATFORMS = {"fb_status": post_facebook, "ig_status": post_instagram}
def save(rows, fields):
    with open(CSV_FILE + ".tmp", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
    os.replace(CSV_FILE + ".tmp", CSV_FILE)
def main(live):
    with open(CSV_FILE, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f); fields, rows = reader.fieldnames, list(reader)
    failed, now = False, datetime.now(IST)
    for row in rows:
        if row["approved"].strip().lower() != "yes": continue
        try: due = datetime.strptime(row["publish_at"].strip(), "%Y-%m-%d %H:%M").replace(tzinfo=IST)
        except ValueError:
            print(f"Row {row['id']}: bad date, use YYYY-MM-DD HH:MM"); failed = True; continue
        if due > now: continue
        for column, publish in PLATFORMS.items():
            if row[column].strip(): continue
            if not live:
                print(f"DRY RUN row {row['id']}: would publish ({column})"); continue
            try:
                row[column] = f"posted:{publish(row)}"; print(f"Row {row['id']}: published ({column})")
            except Exception as e:
                row[column] = "check"; failed = True; print(f"Row {row['id']} {column} failed: {e}")
            save(rows, fields)
    return 1 if failed else 0
if __name__ == "__main__": sys.exit(main("--live" in sys.argv))
