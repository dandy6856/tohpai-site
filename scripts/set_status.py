"""Writes status.json from the "Set game status" form (.github/workflows/set-status.yml)."""
import datetime as dt, re, sys

TH = dt.timezone(dt.timedelta(hours=7))

def parse_back(text, now_th):
    """Thai time as typed → UTC ISO, or raise ValueError. Time only = today (tomorrow if already past)."""
    t = re.sub(r"\s+", " ", text.strip().replace("น.", "").replace("น", "")).strip()
    t = re.sub(r"(\d)\.(\d\d)(?!\d)", r"\1:\2", t)                     # 12.00 → 12:00
    t = re.sub(r"(?i)\s*([ap])\.?\s*m\.?$", lambda m: " " + m.group(1).upper() + "M", t)  # 3pm / 3 p.m. → 3 PM
    dates = ["%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y"]
    times = ["%H:%M", "%I:%M %p", "%I %p", "%H"]
    for tf in times:
        try:
            clock = dt.datetime.strptime(t, tf).time()
        except ValueError:
            continue
        at = dt.datetime.combine(now_th.date(), clock, TH)
        if at <= now_th:
            at += dt.timedelta(days=1)
        return at.astimezone(dt.timezone.utc)
    for df in dates:
        for tf in times:
            try:
                at = dt.datetime.strptime(t, f"{df} {tf}")
            except ValueError:
                continue
            if at.year > 2400:                                        # Buddhist year
                at = at.replace(year=at.year - 543)
            return at.replace(tzinfo=TH).astimezone(dt.timezone.utc)
    raise ValueError(text)


def main():
    import json, os
    state = os.environ["STATE"]
    back = os.environ.get("BACK", "").strip()
    back_utc = None
    if back and state != "ok":
        try:
            back_utc = parse_back(back, dt.datetime.now(TH)).strftime("%Y-%m-%dT%H:%M:00Z")
        except ValueError:
            print(f"::error::อ่านเวลา '{back}' ไม่ออก — ใส่แบบ 15:00 หรือ 3 PM (วันนี้) หรือ 22/12/2026 15:00 · "
                  f"Could not read the time '{back}' — try 15:00, 3 PM or 22/12/2026 15:00")
            sys.exit(1)
    with open("status.json", encoding="utf-8") as f:
        old = json.load(f)
    note = {k: v for k, v in {"th": os.environ.get("NOTE_TH", "").strip(),
                              "en": os.environ.get("NOTE_EN", "").strip()}.items() if v}
    status = {
        "state": state,
        "backUtc": back_utc,
        "note": note if state != "ok" else {},
        "links": old.get("links", {}),
        "updatedUtc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    with open("status.json", "w", encoding="utf-8") as f:
        json.dump(status, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(json.dumps(status, ensure_ascii=False, indent=2))
    if back_utc:
        print("กลับมา (เวลาไทย):", dt.datetime.fromisoformat(back_utc.replace("Z", "+00:00")).astimezone(TH).strftime("%d/%m/%Y %H:%M"))


if __name__ == "__main__":
    main()
