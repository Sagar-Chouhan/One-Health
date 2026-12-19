"""End-to-end POST -> GET -> PUT -> GET probe for all reported modules."""
import io
import os
import sys
import uuid
import zlib
import struct
import datetime as dt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi.testclient import TestClient
from app.main import app
from app.auth.dependencies import get_current_volunteer_id

VOL = 23
TODAY = dt.date.today().isoformat()


def png(w=2, h=2):
    def chunk(t, d):
        c = t + d
        return struct.pack(">I", len(d)) + c + struct.pack(">I", zlib.crc32(c) & 0xFFFFFFFF)

    raw = b"".join(b"\x00" + b"\xff\x00\x00" * w for _ in range(h))
    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(raw))
        + chunk(b"IEND", b"")
    )


PNG = png()
MP4 = b"\x00\x00\x00\x18ftypmp42\x00\x00\x00\x00mp42isom" + b"\x00" * 64
PDF = b"%PDF-1.4\n1 0 obj<</Type/Catalog>>endobj\ntrailer<</Root 1 0 R>>\n%%EOF\n"


def files(photos=0, videos=0, docs=0):
    out = []
    for i in range(photos):
        out.append(("photos", (f"img{i}.png", io.BytesIO(PNG), "image/png")))
    for i in range(videos):
        out.append(("videos", (f"vid{i}.mp4", io.BytesIO(MP4), "video/mp4")))
    for i in range(docs):
        out.append(("documents", (f"doc{i}.pdf", io.BytesIO(PDF), "application/pdf")))
    return out


def summarize(obj, label):
    """Print every place attachments appear in a response tree."""
    found = []

    def walk(node, path):
        if isinstance(node, dict):
            for k, v in node.items():
                if k in ("attachments", "photos", "videos", "documents") and isinstance(v, list):
                    ids = [a.get("attachment_id") for a in v if isinstance(a, dict)]
                    found.append(f"{path}.{k}={ids}")
                else:
                    walk(v, f"{path}.{k}")
        elif isinstance(node, list):
            for i, v in enumerate(node[:3]):
                walk(v, f"{path}[{i}]")

    walk(obj, "")
    print(f"   [{label}] " + ("; ".join(found) if found else "no attachment keys"))


def gps(obj, label):
    def walk(node, path):
        if isinstance(node, dict):
            for k, v in node.items():
                if k in ("latitude", "longitude", "gps_accuracy_m"):
                    print(f"   [{label}] {path}.{k}={v}")
                else:
                    walk(v, f"{path}.{k}")
        elif isinstance(node, list):
            for i, v in enumerate(node[:1]):
                walk(v, f"{path}[{i}]")

    walk(obj, "")


def show(r, label):
    print(f"   {label}: HTTP {r.status_code}")
    if r.status_code >= 400:
        print("      " + r.text[:700])
        return None
    return r.json()


def section(name):
    print("\n" + "=" * 70)
    print(name)
    print("=" * 70)


def main():
    app.dependency_overrides[get_current_volunteer_id] = lambda: VOL
    c = TestClient(app, raise_server_exceptions=False)

    # ---------------- 1. AWARENESS ----------------
    section("1. AWARENESS ACTIVITY")
    r = c.post(
        "/api/awareness-activities",
        data={
            "awareness_activity_id": "1",
            "activity_date": TODAY,
            "village_lgd_code": "90000001",
            "people_reached": "10",
            "topic_other": "probe",
            "latitude": "17.385044",
            "longitude": "78.486671",
            "gps_accuracy_m": "5",
            "client_ref": str(uuid.uuid4())[:20],
        },
        files=files(photos=1, videos=1, docs=1),
    )
    j = show(r, "POST")
    aid = (j or {}).get("awareness_id")
    if j:
        summarize(j, "POST")
        gps(j, "POST")
    if aid:
        g = show(c.get(f"/api/awareness-activities/{aid}"), "GET")
        if g:
            summarize(g, "GET")
            gps(g, "GET")
        p = show(
            c.put(f"/api/awareness-activities/{aid}", data={"people_reached": "20"}, files=files(photos=1)),
            "PUT",
        )
        if p:
            summarize(p, "PUT")
        g = show(c.get(f"/api/awareness-activities/{aid}"), "GET2")
        if g:
            summarize(g, "GET2")

    # ---------------- 2. REFERRAL ----------------
    section("2. REFERRAL")
    r = c.post(
        "/api/referrals",
        data={
            "volunteer_id": str(VOL),
            "referral_stream": "HUMAN",
            "referral_facility_id": "1",
            "village_lgd_code": "90000001",
            "event_date": TODAY,
            "referral_date": TODAY,
            "reason": "probe",
            "description": "probe desc",
            "gps_unavailable_reason": "probe",
        },
        files=files(photos=1, videos=1, docs=2),
    )
    j = show(r, "POST")
    rid = (j or {}).get("referral_id")
    if j:
        summarize(j, "POST")
    if rid:
        g = show(c.get(f"/api/referrals/{rid}"), "GET")
        if g:
            summarize(g, "GET")
        print("   -- PUT: delete all documents, add 1 video --")
        p = show(c.put(f"/api/referrals/{rid}", data={"reason": "edited"}, files=files(videos=1)), "PUT")
        if p:
            summarize(p, "PUT")
        g = show(c.get(f"/api/referrals/{rid}"), "GET2")
        if g:
            summarize(g, "GET2")

    # ---------------- 3. SAMPLE SUPPORT ----------------
    section("3. SAMPLE SUPPORT")
    r = c.post(
        "/api/sample-support",
        data={
            "sample_type_id": "1",
            "sample_date": TODAY,
            "sample_count": "3",
            "village_lgd_code": "90000001",
            "latitude": "17.385044",
            "longitude": "78.486671",
            "gps_accuracy_m": "7",
            "description": "probe",
        },
        files=files(photos=1, videos=1, docs=1),
    )
    j = show(r, "POST")
    sid = (j or {}).get("sample_id")
    if j:
        summarize(j, "POST")
        gps(j, "POST")
    if sid:
        g = show(c.get(f"/api/sample-support/{sid}"), "GET")
        if g:
            summarize(g, "GET")
            gps(g, "GET")
        print("   -- PUT: delete all, add 1 image --")
        p = show(c.put(f"/api/sample-support/{sid}", data={"sample_count": "4"}, files=files(photos=1)), "PUT")
        if p:
            summarize(p, "PUT")
        g = show(c.get(f"/api/sample-support/{sid}"), "GET2")
        if g:
            summarize(g, "GET2")

    # ---------------- 4. CAPACITY BUILDING ----------------
    section("4a. TRAINING IMPARTED")
    r = c.post(
        "/api/capacity-building/training-imparted",
        data={
            "training_id": "1",
            "training_date": TODAY,
            "organised_by": "probe",
            "duration": "2h",
            "remarks": "probe",
            "description": "probe description",
        },
        files=files(photos=1, docs=2),
    )
    j = show(r, "POST")
    tid = (j or {}).get("training_imparted_id") or ((j or {}).get("data") or {}).get("training_imparted_id")
    if j:
        summarize(j, "POST")
    if tid:
        g = show(c.get(f"/api/capacity-building/training-imparted/{tid}"), "GET")
        if g:
            summarize(g, "GET")
        print("   -- PUT: keep 1 doc only --")
        p = show(
            c.put(
                f"/api/capacity-building/training-imparted/{tid}",
                data={"organised_by": "edited"},
                files=files(docs=1),
            ),
            "PUT",
        )
        if p:
            summarize(p, "PUT")
        g = show(c.get(f"/api/capacity-building/training-imparted/{tid}"), "GET2")
        if g:
            summarize(g, "GET2")

    section("4b. TRAINING ATTENDED")
    r = c.post(
        "/api/capacity-building/training-attended",
        data={
            "training_id": "1",
            "training_date": TODAY,
            "venue": "probe",
            "chaired_by": "probe",
            "key_points": "probe",
            "description": "probe description",
        },
        files=files(photos=1, docs=1),
    )
    j = show(r, "POST")
    tid2 = (j or {}).get("training_attended_id") or ((j or {}).get("data") or {}).get("training_attended_id")
    if j:
        summarize(j, "POST")
    if tid2:
        g = show(c.get(f"/api/capacity-building/training-attended/{tid2}"), "GET")
        if g:
            summarize(g, "GET")
        p = show(
            c.put(
                f"/api/capacity-building/training-attended/{tid2}",
                data={"venue": "edited"},
                files=files(docs=1),
            ),
            "PUT",
        )
        if p:
            summarize(p, "PUT")
        g = show(c.get(f"/api/capacity-building/training-attended/{tid2}"), "GET2")
        if g:
            summarize(g, "GET2")

    # ---------------- 5. SUCCESS STORY ----------------
    section("5. SUCCESS STORY")
    r = c.post(
        "/api/success-stories",
        data={
            "title": "probe story",
            "story_date": TODAY,
            "location_text": "probe",
            "one_health_issue": "probe",
            "situation": "probe",
            "action_taken": "probe",
            "outcome": "probe",
            "department_id": "1",
            "description": "probe description",
            "gps_unavailable_reason": "probe",
        },
        files=files(photos=1, docs=1),
    )
    j = show(r, "POST")
    stid = (j or {}).get("story_id") or ((j or {}).get("data") or {}).get("story_id")
    if j:
        summarize(j, "POST")
    if stid:
        g = show(c.get(f"/api/success-stories/{stid}"), "GET")
        if g:
            summarize(g, "GET")
        p = show(
            c.put(f"/api/success-stories/{stid}", data={"title": "probe story edited"}, files=files(photos=1)),
            "PUT",
        )
        if p:
            summarize(p, "PUT")
        g = show(c.get(f"/api/success-stories/{stid}"), "GET2")
        if g:
            summarize(g, "GET2")

    # ---------------- 6. EVENT REPORT ----------------
    section("6. EVENT REPORT")
    meta = c.get("/api/events/form-metadata")
    pop_id = ev_id = None
    if meta.status_code == 200:
        m = meta.json()
        ev_id = m["event_types"][0]["id"] if m.get("event_types") else None
        pop_id = m["population"]["options"][0]["id"] if m.get("population", {}).get("options") else None
    print(f"   meta: event_type={ev_id} population={pop_id}")
    r = c.post(
        "/api/events",
        data={
            "event_type_id": str(ev_id),
            "date": TODAY,
            "time": "10:00:00",
            "village_lgd_code": "90000001",
            "purpose_of_visit": "probe",
            "location_type": "Rural",
            "total_visits": "1",
            "population_type_id": str(pop_id),
            "description": "probe",
            "observations": "probe",
            "action_taken": "probe",
        },
        files=files(photos=1, docs=1),
    )
    j = show(r, "POST")
    eid = (j or {}).get("event_report_id")
    if j:
        summarize(j, "POST")
    if eid:
        g = show(c.get(f"/api/events/{eid}"), "GET")
        if g:
            summarize(g, "GET")
        p = show(c.put(f"/api/events/{eid}", data={"purpose_of_visit": "edited"}, files=files(photos=1)), "PUT")
        if p:
            summarize(p, "PUT")
        g = show(c.get(f"/api/events/{eid}"), "GET2")
        if g:
            summarize(g, "GET2")

    app.dependency_overrides.pop(get_current_volunteer_id, None)


main()
