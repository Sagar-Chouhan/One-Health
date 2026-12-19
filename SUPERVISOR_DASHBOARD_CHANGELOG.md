# OneHealth Supervisor Dashboard Changes

Each file link is followed by the exact affected lines from the current source. The short notes below the code explain what changed.

## Backend

### [backend/app/modules/supervisors/repository.py](backend/app/modules/supervisors/repository.py#L166)

**[Assignment and status query](backend/app/modules/supervisors/repository.py#L171)**

```python
    status_rows = db.execute(
        text(
            """
            SELECT status, array_agg(volunteer_id) AS volunteer_ids
            FROM public.volunteer_registration
            WHERE supervisor_id = :me
            GROUP BY status
            """
        ),
        {"me": supervisor_id},
    ).mappings().all()
    by_status = {r["status"]: len(r["volunteer_ids"]) for r in status_rows}
    team_ids = [volunteer_id for row in status_rows for volunteer_id in row["volunteer_ids"]]
```

**[Activity scope and report dates](backend/app/modules/supervisors/repository.py#L192)**

```python
    if team_ids:
        params = {"ids": team_ids, "pending": list(_PENDING), "from_date": from_date, "to_date": to_date}

        def count_records(table: str, condition: str = "") -> int:
            query = f"SELECT count(*) FROM public.{table} WHERE volunteer_id = ANY(:ids)"
            if from_date is not None:
                query += f" AND {_RECORD_DATES[table]} >= :from_date"
            if to_date is not None:
                query += f" AND {_RECORD_DATES[table]} <= :to_date"
            return db.execute(text(query + condition), params).scalar_one()

        counts.update(
            awaiting_verification=sum(
                count_records(table, " AND verification_status = ANY(:pending)") for table in TABLE_PK_MAP
            ),
            total_visits=count_records("event_report"),
            alerts_generated=count_records("alert"),
            open_alerts=count_records("alert", " AND closure_status = 'OPEN'"),
            referrals=count_records("referral"),
            referrals_followup=count_records("referral", " AND NOT is_followed_up"),
```

**[Returned volunteer counts](backend/app/modules/supervisors/repository.py#L220)**

```python
    return {
        "team_total": len(team_ids),
        "pending_approvals": by_status.get("PENDING", 0),
        "active_count": by_status.get("ACTIVE", 0),
        "suspended_count": by_status.get("SUSPENDED", 0),
        "inactive_count": by_status.get("INACTIVE", 0),
        "rejected_count": by_status.get("REJECTED", 0),
        **counts,
    }
```

**[Registration scope](backend/app/modules/supervisors/repository.py#L240)**

```sql
            FROM public.volunteer_registration v
            LEFT JOIN public.department_master dm ON dm.department_id = v.department_id
            LEFT JOIN public.v_village_hierarchy h ON h.village_lgd_code = v.village_lgd_code
            WHERE v.supervisor_id = :me
            ORDER BY v.created_at DESC, v.volunteer_id DESC
            """
```

**[Team state and district lookup](backend/app/modules/supervisors/repository.py#L265)**

```sql
            SELECT v.volunteer_id, v.volunteer_code, v.volunteer_name, v.status,
                   v.department_id,
                   COALESCE(dm.department_name, v.department_name) AS department_name,
                   pr.profession_name AS designation,
                   h.village_name, d.district_name, h.block_name, st.state_name,
                   v.reg_latitude, v.reg_longitude
            FROM public.volunteer_registration v
            LEFT JOIN public.department_master dm ON dm.department_id = v.department_id
            LEFT JOIN public.profession_master pr ON pr.profession_id = v.profession_id
            LEFT JOIN public.v_village_hierarchy h ON h.village_lgd_code = v.village_lgd_code
            LEFT JOIN public.district_master d ON d.district_lgd_code = v.district_lgd_code
            LEFT JOIN public.state_master st ON st.state_lgd_code = v.state_lgd_code
            WHERE v.supervisor_id = :me
            ORDER BY v.volunteer_name, v.volunteer_id
```

**[Shared lookup for directly assigned volunteers](backend/app/modules/supervisors/repository.py#L375)**

```python
def get_team_volunteer_ids(db: Session, supervisor_id: int) -> list[int]:
    return list(db.execute(
        text("SELECT volunteer_id FROM public.volunteer_registration WHERE supervisor_id = :me"),
        {"me": supervisor_id},
    ).scalars())
```

**[Alert details and scope](backend/app/modules/supervisors/repository.py#L390)**

```sql
            SELECT a.alert_id, a.alert_code, a.volunteer_id, a.description,
                   a.action_taken, a.closure_status, a.current_stage,
                   COALESCE(NULLIF(a.event_category, ''), ac.alert_category_name) AS alert_name,
                   a.risk_level AS severity, dm.department_name AS current_owner,
                   a.alert_date, a.created_at,
                   v.volunteer_name, v.volunteer_code,
                   h.village_name, h.block_name, h.district_name
            FROM public.alert a
            LEFT JOIN public.volunteer_registration v ON v.volunteer_id = a.volunteer_id
            LEFT JOIN public.alert_category_master ac ON ac.alert_category_id = a.alert_category_id
            LEFT JOIN public.department_master dm ON dm.department_id = a.department_id
            LEFT JOIN public.v_village_hierarchy h ON h.village_lgd_code = a.village_lgd_code
            WHERE a.volunteer_id = ANY(:ids)
            ORDER BY a.created_at DESC, a.alert_id DESC
```

**[Additional verification records](backend/app/modules/supervisors/repository.py#L562)**

```python
    additional_types = (
        ("training_attended", "Training attended", "training_date", "t.key_points"),
        ("training_imparted", "Training imparted", "training_date", "t.remarks"),
        ("meeting_attended", "Meeting attended", "meeting_date", "t.remarks"),
        ("success_story", "Success story", "story_date", "t.title"),
        ("area_coverage", "Area coverage", "period_from", "NULL"),
    )
```

**[Assignment checks in alert and verification updates](backend/app/modules/supervisors/repository.py#L437)**

```sql
             WHERE alert_id = :aid AND volunteer_id IN (
                 SELECT volunteer_id FROM public.volunteer_registration WHERE supervisor_id = :me
             )
```

**[Verification update filter](backend/app/modules/supervisors/repository.py#L832)**

```sql
             WHERE {pk_col} = :rid AND volunteer_id IN (
                 SELECT volunteer_id FROM public.volunteer_registration WHERE supervisor_id = :me
             )
```

- `team_summary()` uses one directly assigned roster for status counts and activity totals. `team_total` includes every status, `active_count` counts `ACTIVE`, and `pending_approvals` counts `PENDING`. Optional dates limit activity totals.
- `team_members()` removes same-block matching, keeps one row per volunteer, and returns the registered state, district, and designation. `team_registrations()` keeps assigned registrations even when the village lookup is missing. [Team query](backend/app/modules/supervisors/repository.py#L261) · [Registration query](backend/app/modules/supervisors/repository.py#L231)
- `get_team_volunteer_ids()` checks `supervisor_id` directly. Alerts use stored alert records, and the verification queue covers the same nine record types as the summary. Alert and verification updates check current assignment in SQL. [Assigned IDs](backend/app/modules/supervisors/repository.py#L375) · [Alerts](backend/app/modules/supervisors/repository.py#L382) · [Verification queue](backend/app/modules/supervisors/repository.py#L453)

### [backend/app/modules/supervisors/router.py](backend/app/modules/supervisors/router.py#L71)

**[Summary endpoint](backend/app/modules/supervisors/router.py#L70)**

```python
@router.get("/me/summary", response_model=TeamSummary)
def my_team_summary(
    supervisor_id: int = Depends(get_current_supervisor_id),
    db: Session = Depends(get_db),
    from_date: date | None = None,
    to_date: date | None = None,
):
    """Dashboard counts for the signed-in supervisor's team."""
    if from_date and to_date and from_date > to_date:
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, "From date cannot be after To date.")
    return repository.team_summary(db, supervisor_id, from_date=from_date, to_date=to_date)
```

- The summary endpoint accepts `from_date` and `to_date` and returns `422` for a reversed range. The existing JWT dependency identifies the signed-in active supervisor. [JWT dependency](backend/app/modules/supervisors/dependencies.py#L12)

### [backend/app/modules/supervisors/schemas.py](backend/app/modules/supervisors/schemas.py#L108)

**[Team response](backend/app/modules/supervisors/schemas.py#L108)**

```python
class TeamMember(BaseModel):
    volunteer_id: int
    volunteer_name: str
    volunteer_code: str | None = None
    status: str
    village_name: str | None = None
    district_name: str | None = None
    state_name: str | None = None
    block_name: str | None = None
    department_name: str | None = None
    designation: str | None = None
    reg_latitude: float | None = None
    reg_longitude: float | None = None
    activity: TeamActivity
```

**[Alert fields](backend/app/modules/supervisors/schemas.py#L157)**

```python
    current_stage: str | None = None
    alert_name: str | None = None
    severity: str | None = None
    current_owner: str | None = None
    closure_status: str | None = None
```

- `TeamMember` exposes state and designation alongside district. `AlertRow` exposes the alert name, severity, and current owner.

### [backend/app/modules/supervisors/reports.py](backend/app/modules/supervisors/reports.py#L464)

**[Shared roster lookup](backend/app/modules/supervisors/reports.py#L464)**

```python
def build_report(db: Session, *, supervisor_id: int, report_type: str,
                 from_date: str | None, to_date: str | None) -> dict[str, Any]:
    """Build a single module report: volunteer block + module records."""
    sup = find_by_id(db, supervisor_id) or {}
    ids = get_team_volunteer_ids(db, supervisor_id)
```

**[Referral report linked event scope](backend/app/modules/supervisors/reports.py#L250)**

```sql
            LEFT JOIN public.event_report ev
              ON ev.event_report_id = r.event_report_id AND ev.volunteer_id = ANY(:ids)
            LEFT JOIN public.v_village_hierarchy h ON h.village_lgd_code = r.village_lgd_code
            WHERE r.volunteer_id = ANY(:ids){date_filter}
```

- Module reports reuse the shared assigned roster for counts, rows, and activity. The referral report also scopes its linked event lookup to that roster.

### [backend/app/common/authorization.py](backend/app/common/authorization.py#L6)

**[Direct assignment check](backend/app/common/authorization.py#L6)**

```python
def check_supervisor_jurisdiction(db: Session, supervisor_id: int, volunteer_id: int) -> bool:
    """Check the volunteer's direct assignment to the authenticated supervisor."""
    return db.execute(
        text("""
            SELECT EXISTS (
                SELECT 1 FROM public.volunteer_registration
                WHERE volunteer_id = :v_id AND supervisor_id = :s_id
            )
        """),
        {"v_id": volunteer_id, "s_id": supervisor_id},
    ).scalar_one()
```

- Replaced the same-block permission with a direct match between the record owner's `volunteer_id` and the signed-in `supervisor_id`.

### [backend/app/modules/referrals/router.py](backend/app/modules/referrals/router.py#L108)

**[Required authentication](backend/app/modules/referrals/router.py#L108)**

```python
def list_all_referral_records(
    volunteer_id: Annotated[int | None, Query(gt=0, description="Optional volunteer ID to filter records")] = None,
    supervisor_id: Annotated[int | None, Query(gt=0, description="Optional supervisor ID to filter records")] = None,
    actor: dict = Depends(get_current_actor),
    db: Session = Depends(get_db),
):
```

**[Supervisor ID and row limit](backend/app/modules/referrals/router.py#L133)**

```python
        elif actor.get("role") == "SUPERVISOR":
            if supervisor_id and supervisor_id != actor["supervisor_id"]:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail={
                        "code": "FORBIDDEN",
                        "message": "You are not authorized to view referrals for another supervisor.",
                    },
                )
            s_id = actor.get("supervisor_id")

    records = service.list_all_referrals(
        db, owner_volunteer_id=v_id, supervisor_id=s_id,
        limit=None if actor.get("role") == "SUPERVISOR" else 200,
    )
```

- The referral list now requires sign-in. It uses the supervisor ID from the JWT, returns `403` if a different supervisor is requested, and removes the old 200-row cap for supervisor listings.

### [backend/app/modules/referrals/service.py](backend/app/modules/referrals/service.py#L120)

**[Combined filters](backend/app/modules/referrals/service.py#L126)**

```python
    where_clauses = []
    params: dict = {"limit": limit}

    if owner_volunteer_id is not None:
        where_clauses.append("r.volunteer_id = :volunteer_id")
        params["volunteer_id"] = owner_volunteer_id
    if supervisor_id is not None:
        where_clauses.append("vr.supervisor_id = :supervisor_id")
        params["supervisor_id"] = supervisor_id

    where_sql = f"WHERE {' AND '.join(where_clauses)}" if where_clauses else ""
```

**[Referral read permission](backend/app/modules/referrals/service.py#L235)**

```python
    if supervisor_id is not None and data["supervisor_id"] != supervisor_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail={
                "code": "FORBIDDEN",
                "message": "You can only view referrals from your assigned volunteers.",
            },
        )
```

**[Referral update permission](backend/app/modules/referrals/service.py#L627)**

```python
            if role == "SUPERVISOR" and not check_supervisor_jurisdiction(
                db, actor["supervisor_id"], referral.volunteer_id
            ):
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail={
                        "code": "FORBIDDEN",
                        "message": "You can only modify referrals from your assigned volunteers.",
                    },
                )
```

- Combines the supervisor and optional volunteer filters. Referral detail reads and updates check direct assignment.

### [backend/app/modules/events/router.py](backend/app/modules/events/router.py#L72)

**[Authenticated event list](backend/app/modules/events/router.py#L71)**

```python
@router.get("/all", response_model=dict, status_code=status.HTTP_200_OK)
def list_all_event_reports(
    volunteer_id: int | None = Query(default=None, description="Optional volunteer ID to filter records"),
    actor: dict = Depends(get_current_actor),
    db: Session = Depends(get_db),
):
    """List all event reports.
    - If actor is a COHV volunteer: automatically filtered to that volunteer's records.
    - If volunteer_id is explicitly passed: filtered to that volunteer.
    - Supervisors only see reports from their assigned volunteers.
    """
    v_id = volunteer_id
    if actor and actor.get("role") == "COHV":
        v_id = actor.get("volunteer_id")
    return {
        "success": True,
        "message": "All records fetched successfully",
        "data": service.list_all_event_reports(db, v_id, supervisor_id=actor.get("supervisor_id")),
    }
```

- Requires authentication for the event list and passes the signed-in supervisor's ID to the service.

### [backend/app/modules/events/service.py](backend/app/modules/events/service.py#L329)

**[List scope](backend/app/modules/events/service.py#L329)**

```python
def list_all_event_reports(
    db: Session, volunteer_id: int | None = None, *, supervisor_id: int | None = None
) -> list[dict[str, Any]]:
    return repository.list_all(db, volunteer_id, supervisor_id=supervisor_id)
```

**[Detail permission](backend/app/modules/events/service.py#L357)**

```python
    if (volunteer_id is not None and record["volunteer_id"] != volunteer_id) or (
        supervisor_id is not None and not check_supervisor_jurisdiction(db, supervisor_id, record["volunteer_id"])
    ):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail={
                "code": "FORBIDDEN",
                "message": "You are not authorized to view this event report.",
            },
        )
```

- Forwards the supervisor filter and checks direct assignment for event detail reads.

### [backend/app/modules/events/repository.py](backend/app/modules/events/repository.py#L439)

**[List predicates](backend/app/modules/events/repository.py#L493)**

```sql
            WHERE (CAST(:volunteer_id AS BIGINT) IS NULL OR e.volunteer_id = :volunteer_id)
              AND (CAST(:supervisor_id AS INTEGER) IS NULL OR vr.supervisor_id = :supervisor_id)
```

**[Bound filter values](backend/app/modules/events/repository.py#L501)**

```python
        {"volunteer_id": volunteer_id, "supervisor_id": supervisor_id},
```

- Applies the supervisor and optional volunteer filters together in the event list query.

### [backend/app/modules/awareness/router.py](backend/app/modules/awareness/router.py#L34)

**[Authenticated awareness list](backend/app/modules/awareness/router.py#L33)**

```python
@router.get("/all", response_model=AwarenessAllResponse, status_code=status.HTTP_200_OK)
def list_all_awareness_activities(
    volunteer_id: int | None = None,
    actor: dict = Depends(get_current_actor),
    db: Session = Depends(get_db),
):
    v_id = volunteer_id
    if actor and actor.get("role") == "COHV":
        v_id = actor.get("volunteer_id")
    supervisor_id = actor.get("supervisor_id") if actor else None
    return {
        "success": True,
        "message": "All records fetched successfully",
        "data": service.list_all_activities(db, v_id, supervisor_id=supervisor_id),
    }
```

- Requires authentication for the awareness list and forwards the signed-in supervisor's ID.

### [backend/app/modules/awareness/service.py](backend/app/modules/awareness/service.py#L141)

**[List scope](backend/app/modules/awareness/service.py#L141)**

```python
def list_all_activities(
    db: Session, volunteer_id: int | None = None, *, supervisor_id: int | None = None
) -> list[dict]:
    return repository.list_all(db, volunteer_id, supervisor_id=supervisor_id)
```

**[Detail permission](backend/app/modules/awareness/service.py#L169)**

```python
    if (volunteer_id is not None and record["volunteer_id"] != volunteer_id) or (
        supervisor_id is not None and not check_supervisor_jurisdiction(db, supervisor_id, record["volunteer_id"])
    ):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail={
                "code": "FORBIDDEN",
                "message": "You are not authorized to view this awareness activity.",
            },
        )
```

- Passes the supervisor filter to the query and checks direct assignment for detail reads.

### [backend/app/modules/awareness/repository.py](backend/app/modules/awareness/repository.py#L206)

**[List assignment filter](backend/app/modules/awareness/repository.py#L206)**

```python
def list_all(
    db: Session, volunteer_id: int | None = None, *, supervisor_id: int | None = None
) -> list[dict[str, Any]]:
    where_sql = "WHERE a.volunteer_id = :volunteer_id" if volunteer_id is not None else "WHERE 1=1"
    params: dict[str, Any] = {}
    if volunteer_id is not None:
        params["volunteer_id"] = volunteer_id
    if supervisor_id is not None:
        where_sql += " AND vr.supervisor_id = :supervisor_id"
        params["supervisor_id"] = supervisor_id
```

- Adds `vr.supervisor_id = :supervisor_id` for supervisor listing requests.

### [backend/app/modules/sample_support/router.py](backend/app/modules/sample_support/router.py#L27)

**[Authenticated sample-support list](backend/app/modules/sample_support/router.py#L25)**

```python
@router.get("/all", response_model=SampleSupportAllResponse, status_code=status.HTTP_200_OK)
@router.get("", response_model=SampleSupportAllResponse, status_code=status.HTTP_200_OK, include_in_schema=False)
def list_all_sample_support(
    volunteer_id: int | None = None,
    actor: dict = Depends(get_current_actor),
    db: Session = Depends(get_db),
):
    """Retrieve all sample support records."""
    v_id = volunteer_id
    if actor and actor.get("role") == "COHV":
        v_id = actor.get("volunteer_id")
    supervisor_id = actor.get("supervisor_id") if actor else None
    return {
        "success": True,
        "message": "All records fetched successfully",
        "data": service.list_all_samples(db, v_id, supervisor_id=supervisor_id),
    }
```

- Requires authentication for both sample-support list routes and forwards the signed-in supervisor's ID.

### [backend/app/modules/sample_support/service.py](backend/app/modules/sample_support/service.py#L145)

**[List scope](backend/app/modules/sample_support/service.py#L145)**

```python
def list_all_samples(
    db: Session, volunteer_id: int | None = None, *, supervisor_id: int | None = None
) -> list[dict]:
    return repository.list_all(db, volunteer_id, supervisor_id=supervisor_id)
```

**[Detail permission](backend/app/modules/sample_support/service.py#L176)**

```python
    if (volunteer_id is not None and raw["volunteer_id"] != volunteer_id) or (
        supervisor_id is not None and not check_supervisor_jurisdiction(db, supervisor_id, raw["volunteer_id"])
    ):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail={
                "code": "FORBIDDEN",
                "message": "You are not authorized to view this sample support record.",
            },
        )
```

- Passes the supervisor filter to the query and checks direct assignment for detail reads.

### [backend/app/modules/sample_support/repository.py](backend/app/modules/sample_support/repository.py#L209)

**[List assignment filter](backend/app/modules/sample_support/repository.py#L216)**

```python
        JOIN public.v_village_hierarchy vh ON vh.village_lgd_code = s.village_lgd_code
    """
    where_sql = "WHERE s.volunteer_id = :volunteer_id" if volunteer_id is not None else "WHERE 1=1"
    params: dict[str, Any] = {}
    if volunteer_id is not None:
        params["volunteer_id"] = volunteer_id
    if supervisor_id is not None:
        where_sql += " AND vr.supervisor_id = :supervisor_id"
        params["supervisor_id"] = supervisor_id
```

- Restricts the sample-support list to records from assigned volunteers.

### [backend/app/modules/success_stories/router.py](backend/app/modules/success_stories/router.py#L29)

**[Success-stories list scope](backend/app/modules/success_stories/router.py#L28)**

```python
@router.get("/all", response_model=SuccessStoryAllResponse, status_code=status.HTTP_200_OK)
def list_all_success_stories(
    volunteer_id: int | None = None,
    actor: dict | None = Depends(get_optional_actor),
    db: Session = Depends(get_db),
):
    """Retrieve all success stories."""
    v_id = volunteer_id
    if actor and actor.get("role") == "COHV":
        v_id = actor.get("volunteer_id")
    supervisor_id = actor.get("supervisor_id") if actor else None
    return {
        "success": True,
        "message": "All records fetched successfully",
        "data": service.list_all_stories(db, v_id, supervisor_id=supervisor_id),
    }

```

- Passes the supervisor ID for signed-in supervisor requests. The public success-stories feed is still available.

### [backend/app/modules/success_stories/service.py](backend/app/modules/success_stories/service.py#L115)

**[List scope](backend/app/modules/success_stories/service.py#L115)**

```python
def list_all_stories(
    db: Session, volunteer_id: int | None = None, *, supervisor_id: int | None = None
) -> list[dict]:
    return repository.list_all(db, volunteer_id, supervisor_id=supervisor_id)
```

**[Detail permission](backend/app/modules/success_stories/service.py#L146)**

```python
    if (volunteer_id is not None and raw["volunteer_id"] != volunteer_id) or (
        supervisor_id is not None and not check_supervisor_jurisdiction(db, supervisor_id, raw["volunteer_id"])
    ):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail={
                "code": "FORBIDDEN",
                "message": "You are not authorized to view this success story.",
            },
        )
```

- Forwards supervisor scope and checks direct assignment for detail reads.

### [backend/app/modules/success_stories/repository.py](backend/app/modules/success_stories/repository.py#L226)

**[List assignment filter](backend/app/modules/success_stories/repository.py#L226)**

```python
def list_all(
    db: Session, volunteer_id: int | None = None, *, supervisor_id: int | None = None
) -> list[dict[str, Any]]:
    where_sql = "WHERE s.volunteer_id = :volunteer_id" if volunteer_id is not None else "WHERE 1=1"
    params: dict[str, Any] = {}
    if volunteer_id is not None:
        params["volunteer_id"] = volunteer_id
    if supervisor_id is not None:
        where_sql += " AND vr.supervisor_id = :supervisor_id"
        params["supervisor_id"] = supervisor_id
```

- Filters the success-stories list by direct assignment for supervisor requests.

### [backend/app/modules/attachments/router.py](backend/app/modules/attachments/router.py#L47)

**[Attachment ownership](backend/app/modules/attachments/router.py#L47)**

```python
def authorize_attachment(db: Session, actor: dict | None, row) -> None:
    public_story = row["entity_type"] == "SUCCESS_STORY"
    if actor is None:
        if not public_story:
            raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Sign in to access this attachment.")
        return

    role = actor.get("role")
    if role == "SUPERVISOR" and not check_supervisor_jurisdiction(
        db, actor["supervisor_id"], row["volunteer_id"]
    ):
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Attachment belongs to a volunteer outside your team.")
    if role == "COHV" and not public_story and row["volunteer_id"] != actor.get("volunteer_id"):
        raise HTTPException(status.HTTP_403_FORBIDDEN, "You are not authorized to access this attachment.")
```

**[Legacy private link check](backend/app/modules/attachments/router.py#L78)**

```python
    row = db.execute(
        text("""
            SELECT volunteer_id, entity_type
            FROM public.attachment
            WHERE storage_path = :path AND COALESCE(is_deleted, FALSE) = FALSE
            ORDER BY attachment_id DESC LIMIT 1
        """),
        {"path": storage_path},
    ).mappings().one_or_none()
    if row is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Attachment not found.")
    authorize_attachment(db, actor, row)
```

**[Private upload response](backend/app/modules/attachments/router.py#L97)**

```python
    async def get_response(self, path: str, scope):
        relative = Path(self.folder, path)
        private = bool(relative.parts and relative.parts[0].lower() in PRIVATE_UPLOAD_FOLDERS)
        if private:
            await run_in_threadpool(self._authorize, Request(scope), relative.as_posix())
        response = await super().get_response(path, scope)
        if private:
            response.headers["Cache-Control"] = "private, no-store"
        return response
```

**[Download lookup excludes deleted files](backend/app/modules/attachments/router.py#L198)**

```python
            SELECT attachment_id, volunteer_id, entity_type, entity_id,
                   file_kind, file_name, storage_path, mime_type, size_bytes
            FROM public.attachment
            WHERE attachment_id = :attachment_id
              AND COALESCE(is_deleted, FALSE) = FALSE
            """
        ),
        {"attachment_id": attachment_id},
    ).mappings().one_or_none()

    if not row:
        raise HTTPException(status_code=404, detail="Attachment not found.")

    authorize_attachment(db, actor, row)
```

- Checks assignment for attachment views, downloads, and metadata. Private upload links use the same check, and downloads and metadata exclude soft-deleted files.

### [backend/app/main.py](backend/app/main.py#L349)

**[Upload mounts](backend/app/main.py#L349)**

```python
app.mount("/uploads", UploadFiles(directory=settings.UPLOAD_DIR), name="uploads")
app.mount("/api/uploads", UploadFiles(directory=settings.UPLOAD_DIR), name="api_uploads")
```

**[Event media check](backend/app/main.py#L377)**

```python
def serve_event_media(code: str, filename: str, request: Request, db: Session = Depends(get_db)):
    file_path = (settings.UPLOAD_DIR / "events" / sanitize_filename(code).replace(".", "_") / sanitize_filename(filename)).resolve()
    if not str(file_path).startswith(str(settings.UPLOAD_DIR.resolve())) or not file_path.is_file():
        raise HTTPException(status_code=404, detail="File not found")
    authorize_upload_path(request, db, file_path.relative_to(settings.UPLOAD_DIR.resolve()).as_posix())
    return FileResponse(file_path, headers={"Cache-Control": "private, no-store"})
```

**[Referral media check](backend/app/main.py#L385)**

```python
def serve_referral_media(code: str, filename: str, request: Request, db: Session = Depends(get_db)):
    file_path = (settings.UPLOAD_DIR / "referrals" / sanitize_filename(code).replace(".", "_") / sanitize_filename(filename)).resolve()
    if not str(file_path).startswith(str(settings.UPLOAD_DIR.resolve())) or not file_path.is_file():
        raise HTTPException(status_code=404, detail="File not found")
    authorize_upload_path(request, db, file_path.relative_to(settings.UPLOAD_DIR.resolve()).as_posix())
    return FileResponse(file_path, headers={"Cache-Control": "private, no-store"})
```

**[Sample media check](backend/app/main.py#L425)**

```python
    if file_path.is_file() and str(file_path).startswith(str(settings.UPLOAD_DIR.resolve())):
        authorize_upload_path(request, db, file_path.relative_to(settings.UPLOAD_DIR.resolve()).as_posix())
        return FileResponse(file_path, headers={"Cache-Control": "private, no-store"})
```

- Routes upload mounts and direct event, referral, and sample media links through the private attachment check. Private responses use `Cache-Control: private, no-store`.

## Frontend

### [frontend/src/features/Dashboard/Supervisor/pages/SupervisorDashboardPage.jsx](frontend/src/features/Dashboard/Supervisor/pages/SupervisorDashboardPage.jsx#L79)

**[Live data and loading errors](frontend/src/features/Dashboard/Supervisor/pages/SupervisorDashboardPage.jsx#L50)**

```jsx
    async function loadDashboardData() {
      try {
        const [prof, sum, vols, geo] = await Promise.all([
          getSupervisorProfile(),
          getSupervisorSummary(),
          getSupervisorVolunteers(),
          getSupervisorGeoData(),
        ]);

        if (!alive) return;
        setProfile(prof);
        setSummary(sum);
        setVolunteers(vols);
        setGeoData(geo);
      } catch (err) {
        if (alive) setLoadError(true);
        console.error("Error loading supervisor dashboard:", err);
      } finally {
        if (alive) setLoading(false);
      }
```

**[Header count](frontend/src/features/Dashboard/Supervisor/pages/SupervisorDashboardPage.jsx#L79)**

```jsx
  const teamCount = summary?.team_total;
```

**[District and state header](frontend/src/features/Dashboard/Supervisor/pages/SupervisorDashboardPage.jsx#L88)**

```jsx
  const scopeText = useMemo(() => {
    return [p.district, p.state]
      .filter(Boolean)
      .join(", ");
  }, [p.district, p.state]);
```

- The header reads `team_total` and displays district and state. The page loads the real profile, counts, roster, and map data, then shows an error if loading fails.

### [frontend/src/features/Dashboard/Supervisor/components/AtAGlanceTiles.jsx](frontend/src/features/Dashboard/Supervisor/components/AtAGlanceTiles.jsx#L5)

**[Active count](frontend/src/features/Dashboard/Supervisor/components/AtAGlanceTiles.jsx#L19)**

```jsx
        <div className="card-val">{s.active_count ?? "—"}</div>
```

**[Pending and record counts](frontend/src/features/Dashboard/Supervisor/components/AtAGlanceTiles.jsx#L67)**

```jsx
        <div className="card-val">{s.pending_approvals ?? "—"}</div>
        <div className="card-sub">Pending COHV approvals</div>
```

**[Awaiting verification count](frontend/src/features/Dashboard/Supervisor/components/AtAGlanceTiles.jsx#L35)**

```jsx
        <div className="card-val">{s.awaiting_verification ?? "—"}</div>
```

**[Open alerts count](frontend/src/features/Dashboard/Supervisor/components/AtAGlanceTiles.jsx#L51)**

```jsx
        <div className="card-val">{s.open_alerts ?? "—"}</div>
```

**[Referral follow-up count](frontend/src/features/Dashboard/Supervisor/components/AtAGlanceTiles.jsx#L83)**

```jsx
        <div className="card-val">{s.referrals_followup ?? "—"}</div>
```

- **COHVs supervised** uses `active_count`, and **Pending COHV approvals** uses `pending_approvals`. Record cards use the corresponding summary fields.

### [frontend/src/features/Dashboard/Supervisor/service.js](frontend/src/features/Dashboard/Supervisor/service.js#L32)

**[Supervisor profile](frontend/src/features/Dashboard/Supervisor/service.js#L32)**

```javascript
export async function getSupervisorProfile() {
  const me = await apiAuthGet("/api/supervisors/me", {}, { noCache: true });
  return {
    name: me.supervisor_name,
    title: me.designation || "",
    pillarLabel: me.department_name || me.cohv_type || "",
    district: me.district_name || "",
    block: me.block_name || "",
    state: me.state_name || "",
  };
}
```

**[Summary and assigned roster](frontend/src/features/Dashboard/Supervisor/service.js#L47)**

```javascript
export async function getSupervisorSummary(params = {}) {
  return apiAuthGet("/api/supervisors/me/summary", params, { noCache: true });
}

/**
 * GET volunteers assigned to this supervisor directly from database
 */
export async function getSupervisorVolunteers() {
  const team = await apiAuthGet("/api/supervisors/me/team", {}, { noCache: true });
  return team.map((v) => ({
    ...v,
    id: v.volunteer_id,
    name: v.volunteer_name,
    village: v.village_name || "",
    district: v.district_name || "",
    state: v.state_name || "",
    designation: v.designation || "Community Volunteer",
    pillarLabel: v.department_name || "",
    latitude: v.reg_latitude,
    longitude: v.reg_longitude,
  }));
}
```

**[Map boundary data](frontend/src/features/Dashboard/Supervisor/service.js#L73)**

```javascript
export async function getSupervisorGeoData() {
  await ensureGlobalData();
  return {
    states: window.OH_INDIA_GEO?.features || [],
    districts: window.OH_DISTRICTS_GEO?.features || [],
  };
}
```

**[Dashboard CSV fields](frontend/src/features/Dashboard/Supervisor/service.js#L101)**

```javascript
export function exportVolunteersCSV(volunteers, activeMetrics, filename = "cohv-volunteer-performance.csv") {
  const metrics = activeMetrics || METRICS;
  const headers = ["Volunteer Name", "Designation", "Village", "District", "State", "Pillar", ...metrics.map((m) => m.l), "Total"];

  const rows = volunteers.map((v) => {
    const act = v.activity || {};
    const metricVals = metrics.map((m) => act[m.k] || 0);
    const total = metricVals.reduce((a, b) => a + b, 0);
    return [
      `"${(v.name || "").replace(/"/g, '""')}"`,
      `"${(v.designation || "").replace(/"/g, '""')}"`,
      `"${(v.village || "").replace(/"/g, '""')}"`,
      `"${(v.district || "").replace(/"/g, '""')}"`,
      `"${(v.state || "").replace(/"/g, '""')}"`,
      `"${(v.pillarLabel || "").replace(/"/g, '""')}"`,
      ...metricVals,
      total
    ].join(",");
  });
```

- Fetches the profile, summary, and roster through authenticated APIs. Removes the hardcoded supervisor ID, fabricated volunteer codes, and the default `ACTIVE` status.
- Loads state and district map boundaries. The dashboard CSV now contains `District` and `State` columns in place of `Block`. [CSV columns](frontend/src/features/Dashboard/Supervisor/service.js#L101)

### [frontend/src/features/Dashboard/Supervisor/components/DataMapSection.jsx](frontend/src/features/Dashboard/Supervisor/components/DataMapSection.jsx#L21)

**[Location and export filenames](frontend/src/features/Dashboard/Supervisor/components/DataMapSection.jsx#L19)**

```jsx
  const p = profile || {};
  const teamLength = (volunteers || []).length;
  const location = [p.district, p.state].filter(Boolean).join(" · ");
  const exportArea = (p.district || p.state || "team").replace(/[^\p{L}\p{N}-]+/gu, "-");

  const handleExcelExport = useCallback(() => {
    const activeMetricsList = METRICS.filter((m) => shownMetrics[m.k]);
    exportVolunteersCSV(volunteers, activeMetricsList, `volunteer-performance-${exportArea}.csv`);
  }, [volunteers, shownMetrics, exportArea]);

  const handleImageExport = useCallback(() => {
    if (chartRef.current?.exportImage) {
      chartRef.current.exportImage(`volunteer-chart-${exportArea}.png`);
    }
  }, [exportArea]);
```

**[Roster shared by map and chart](frontend/src/features/Dashboard/Supervisor/components/DataMapSection.jsx#L87)**

```jsx
      <div className="mapsplit">
        <SupervisorMap
          profile={p}
          volunteers={volunteers}
          geoData={geoData}
          isLoading={isLoading}
        />

        <VolunteerPerformanceChart
          ref={chartRef}
          volunteers={volunteers}
          shownMetrics={shownMetrics}
          onToggleMetric={onToggleMetric}
          selectedVolunteer={selectedVolunteer}
          onSelectVolunteer={setSelectedVolunteer}
          isLoading={isLoading}
        />
```

- Uses district and state in the Data Map header and chips. The map, volunteer list, chart, and CSV share the assigned roster. Export filenames use district or state.

### [frontend/src/features/Dashboard/Supervisor/data/supervisorGeography.js](frontend/src/features/Dashboard/Supervisor/data/supervisorGeography.js#L9)

**[Volunteer grouping and recorded GPS](frontend/src/features/Dashboard/Supervisor/data/supervisorGeography.js#L30)**

```javascript

  if (profile?.state) {
    const state = getState(profile.state);
    if (profile.district) getDistrict(state, profile.district);
  }
  for (const volunteer of volunteers) {
    const district = getDistrict(getState(volunteer.state), volunteer.district);
    district.volunteers.push(volunteer);
    district.records += metrics.reduce((count, { k }) => count + (Number(volunteer.activity?.[k]) || 0), 0);
    if (!district.coordinates && Number.isFinite(volunteer.longitude) && Number.isFinite(volunteer.latitude)) {
      district.coordinates = [volunteer.longitude, volunteer.latitude];
    }
  }

  return states;
}
```

**[District boundaries and GPS fallback](frontend/src/features/Dashboard/Supervisor/data/supervisorGeography.js#L47)**

```javascript
export function getStateMap(geoData, state, selectedDistrictId) {
  const stateFeature = geoData?.states?.find(({ properties }) => locationKey(properties.n) === state?.id);
  const stateCode = stateFeature?.properties.c;
  const groups = state?.districts;
  const districts = new Map();

  for (const { properties, geometry } of geoData?.districts || []) {
    if (!stateCode || properties.s !== stateCode || !geometry) continue;
    const id = districtKey(properties.n);
    if (selectedDistrictId && selectedDistrictId !== id) continue;
    districts.set(id, {
      id, name: groups?.get(id)?.name || properties.n, state: state.name, geometry,
    });
  }

  for (const group of groups?.values() || []) {
    if (selectedDistrictId && selectedDistrictId !== group.id) continue;
    if (!districts.has(group.id) && group.coordinates) {
      districts.set(group.id, {
        id: group.id, name: group.name, state: state.name, center: group.coordinates,
      });
    }
  }

  return {
    stateOutline: selectedDistrictId ? null : stateFeature?.geometry,
    districts: [...districts.values()],
  };
}
```

- Groups assigned volunteers and activity by state and district. Matches districts to bundled boundaries, with recorded GPS as a marker fallback where a boundary is unavailable.

### [frontend/src/features/Dashboard/Supervisor/components/SupervisorMap.jsx](frontend/src/features/Dashboard/Supervisor/components/SupervisorMap.jsx#L235)

**[State and district selection](frontend/src/features/Dashboard/Supervisor/components/SupervisorMap.jsx#L235)**

```jsx
  const states = useMemo(() => groupTeamLocations(profile, volunteers, METRICS), [profile, volunteers]);
  const activeState = states.get(selectedStateId) || states.values().next().value;
  const districtGroups = activeState?.districts;
  const activeDistrict = districtGroups?.get(selectedDistrictId);
  const { stateOutline, districts } = useMemo(
    () => getStateMap(geoData, activeState, activeDistrict?.id),
    [geoData, activeState, activeDistrict?.id],
  );
```

**[Totals for the visible area](frontend/src/features/Dashboard/Supervisor/components/SupervisorMap.jsx#L288)**

```jsx
  const visibleGroups = activeDistrict ? [activeDistrict] : [...(districtGroups?.values() || [])];
  const totalVolunteersCount = visibleGroups.reduce((count, group) => count + group.volunteers.length, 0);
  const totalRecords = visibleGroups.reduce((count, group) => count + group.records, 0);
  const maxDistrictRecords = Math.max(0, ...visibleGroups.map((group) => group.records));
  const maxDistrictVolunteers = Math.max(0, ...visibleGroups.map((group) => group.volunteers.length));
```

**[Map card and canvas sizing](frontend/src/features/Dashboard/Supervisor/components/SupervisorMap.jsx#L522)**

```jsx
        display: "flex",
        flexDirection: "column",
```

**[Canvas fills the map card](frontend/src/features/Dashboard/Supervisor/components/SupervisorMap.jsx#L643)**

```jsx
          position: "relative",
          width: "100%",
          flex: "1 0 auto",
          height: "clamp(380px, 48vh, 490px)",
          minHeight: "360px",
```

**[Heatmap legend below the canvas](frontend/src/features/Dashboard/Supervisor/components/SupervisorMap.jsx#L894)**

```jsx
          </div>
        )}
      </div>
      ) : <SupervisorMapEmptyState area={activeDistrict?.name || activeState?.name} onRetry={onRetry} />}

      {mapProjection && (
        <div
          role="group"
          aria-label="Heatmap legend"
          style={{
            borderTop: "1px solid #e2e8f0",
            padding: "8px 12px",
            display: "flex",
            flexWrap: "wrap",
            alignItems: "center",
            gap: "6px 10px",
            fontSize: "11px",
            fontWeight: 600,
            color: "#475569",
          }}
        >
          <span style={{ color: "#0f172a" }}>
            Heatmap ({heatMetric === "records" ? "Records" : "Volunteers"})
```

**[Legend maximum for the selected metric](frontend/src/features/Dashboard/Supervisor/components/SupervisorMap.jsx#L927)**

```jsx
          <span style={{ color: "#c2410c" }}>
            High ({heatMetric === "records" ? maxDistrictRecords : maxDistrictVolunteers})
          </span>
        </div>
      )}
```

- Adds state and district filters, district activity details, and state-level totals. Removes the block-level view.
- Matches the **Volunteer Activity Breakdown** card height when both appear in the same row. The heatmap legend sits directly below the map, and the cards stack on mobile. [Map card](frontend/src/features/Dashboard/Supervisor/components/SupervisorMap.jsx#L522) · [Legend](frontend/src/features/Dashboard/Supervisor/components/SupervisorMap.jsx#L902)

### [frontend/src/features/Dashboard/Supervisor/components/VolunteerListingModal.jsx](frontend/src/features/Dashboard/Supervisor/components/VolunteerListingModal.jsx#L47)

**[Location column headers](frontend/src/features/Dashboard/Supervisor/components/VolunteerListingModal.jsx#L48)**

```jsx
                <th>Volunteer</th>
                <th>Pillar</th>
                <th>District</th>
                <th>State</th>
                <th>Village</th>
```

**[Location cells](frontend/src/features/Dashboard/Supervisor/components/VolunteerListingModal.jsx#L87)**

```jsx
                    <td>{v.district || "—"}</td>
                    <td>{v.state || "—"}</td>
                    <td>{v.village || v.panchayat || "—"}</td>
```

- Replaces the `Block` column with `District` and `State`.

### [frontend/src/features/Dashboard/Supervisor/components/VolunteerPerformanceChart.jsx](frontend/src/features/Dashboard/Supervisor/components/VolunteerPerformanceChart.jsx#L97)

**[Location fields in chart data](frontend/src/features/Dashboard/Supervisor/components/VolunteerPerformanceChart.jsx#L118)**

```jsx
      const id = String(vol.id || vol.volunteer_id || vol.uuid || "").trim();
      const name = String(vol.name || vol.volunteer_name || vol.fullName || "Volunteer").trim();
      const designation = String(vol.designation || vol.role || "").trim();
      const district = String(vol.district || vol.district_name || "").trim();
      const village = String(vol.village || vol.panchayat || "").trim();
```

**[Mapped chart row fields](frontend/src/features/Dashboard/Supervisor/components/VolunteerPerformanceChart.jsx#L143)**

```jsx
      return {
        id,
        name,
        designation,
        district,
        village,
```

- Removes the unused block field from the data prepared for the chart.

### [frontend/src/pages/SupervisorApprovals.jsx](frontend/src/pages/SupervisorApprovals.jsx#L284)

**[Fresh queue requests and API alert fields](frontend/src/pages/SupervisorApprovals.jsx#L284)**

```jsx
  const loadAll = useCallback(() => {
    setLoading(true);
    Promise.all([
      apiAuthGet("/api/supervisors/me/registrations", {}, { noCache: true }),
      apiAuthGet("/api/supervisors/me/alerts", {}, { noCache: true }),
      apiAuthGet("/api/supervisors/me/verifications", {}, { noCache: true }),
      apiGet("/api/departments").catch(() => []),
    ])
      .then(([regRows, alertRows, verifRows, deptRows]) => {
        setRegs(regRows || []);
        const rawAlerts = alertRows || [];
        const normalized = rawAlerts.map((al) => ({
          ...al,
          alert_name: al.alert_name || "Alert",
          volunteer_name: al.volunteer_name || "—",
          volunteer_code: al.volunteer_code || "—",
          severity: al.severity || "—",
          village_name: al.village_name || "—",
          stage: al.current_stage?.replaceAll("_", " ") || "—",
          current_owner: al.current_owner || "—",
        }));
        setAlerts(normalized);
        setVerifs(verifRows || []);
        setDepartments(deptRows || []);
      })
      .catch((e) => {
        if (e.status === 401) navigate("/");
        else toast(e.message || "Failed to load approval queues");
      })
      .finally(() => setLoading(false));
  }, [navigate, toast]);
```

**[Refresh after alert action](frontend/src/pages/SupervisorApprovals.jsx#L343)**

```jsx
      const res = await apiAuthPost(`/api/supervisors/me/alerts/${aid}/action`, {
        action,
        department: targetDepartment,
        remarks: targetDepartment ? `Escalated to ${targetDepartment}` : undefined,
      });
      loadAll();
      toast(res.message || (targetDepartment ? `Alert escalated to ${targetDepartment}. Notification sent.` : "Alert updated."));
```

**[Queue badge counts](frontend/src/pages/SupervisorApprovals.jsx#L418)**

```jsx
  const cntRegs = useMemo(() => regs.filter((r) => r.status === "PENDING").length, [regs]);
  const cntAlerts = useMemo(() => alerts.filter((a) => a.closure_status === "OPEN").length, [alerts]);
  // Dynamic pending count matching screenshot (SUBMITTED + UNDER_REVIEW)
  const cntVerify = useMemo(
    () => verifs.filter((v) => ["SUBMITTED", "UNDER_REVIEW"].includes(v.verification_status)).length,
    [verifs]
  );
```

- Fetches current approvals, alerts, and verification data. Badges use the actual statuses, alert details use the API values, and alert actions refresh the queue.

### [frontend/src/features/Report/report.service.js](frontend/src/features/Report/report.service.js#L54)

**[Shared summary and referral endpoint](frontend/src/features/Report/report.service.js#L54)**

```javascript
  getSupervisorSummary,

  /**
   * Get referral tracking rows directly from DB
   */
  async getReferrals() {
    const res = await apiAuthGet("/api/referrals/all", {}, { noCache: true });
    return res.data.map((r) => ({
```

**[PDF profile fields](frontend/src/features/Report/report.service.js#L125)**

```javascript
  exportPdf(fromDate, toDate, supervisorInfo, summary) {
    const { name, pillarLabel: dept, block, district: dist, state } = supervisorInfo;
    const genDate = new Date().toLocaleString("en-IN", { dateStyle: "medium", timeStyle: "short" });
```

**[PDF totals and target cells](frontend/src/features/Report/report.service.js#L209)**

```javascript
    const awareness = s.awareness ?? 0;
    const samples = s.samples ?? 0;
    const trainingsImp = s.trainings_imparted ?? 0;
    const trainingsAtt = s.trainings_attended ?? 0;
    const openAlerts = s.open_alerts ?? 0;

    const tableData = [
      ["COHV Community Household Visits", "", String(visits), "", "Visits", ""],
      ["Syndromic Health Alerts Raised", "", String(alerts), String(openAlerts), "Alerts", ""],
      ["Referrals to Health Facilities", "", String(referrals), "", "Referrals", ""],
      ["Follow-ups Completed on Referrals", String(referrals), String(completedFollowups), String(pendingFollowups), "Cases", referrals > 0 ? `${Math.round((completedFollowups / referrals) * 100)}%` : ""],
      ["Community Awareness Activities Held", "", String(awareness), "", "Events", ""],
      ["Sample Support & Diagnostics", "", String(samples), "", "Samples", ""],
      ["Trainings Imparted & Attended", "", String(trainingsImp + trainingsAtt), "", "Sessions", ""],
    ];
```

**[CSV profile and activity data](frontend/src/features/Report/report.service.js#L308)**

```javascript
  exportExcel(fromDate, toDate, supervisorInfo, summary) {
    const { name, block, district: dist } = supervisorInfo;

    const s = summary || {};
    const visits = s.total_visits ?? 0;
    const alerts = s.alerts_generated ?? 0;
    const referrals = s.referrals ?? 0;
    const pendingFollowups = s.referrals_followup ?? 0;
    const completedFollowups = Math.max(0, referrals - pendingFollowups);
    const awareness = s.awareness ?? 0;
    const samples = s.samples ?? 0;
    const trainingsImp = s.trainings_imparted ?? 0;
    const trainingsAtt = s.trainings_attended ?? 0;
    const openAlerts = s.open_alerts ?? 0;
```

- Reuses the authenticated dashboard summary and fetches scoped referrals and verification records. PDF and CSV use `summary.samples` and remove fixed locations, fabricated visit targets, and unsupported percentages.

### [frontend/src/features/Report/hooks/useReports.js](frontend/src/features/Report/hooks/useReports.js#L9)

**[Default reporting period](frontend/src/features/Report/hooks/useReports.js#L9)**

```javascript
function defaultDateRange() {
  const to = new Date();
  const from = new Date(to.getFullYear(), to.getMonth(), to.getDate() - 29);
  const fmt = (d) => [d.getFullYear(), d.getMonth() + 1, d.getDate()]
    .map((part) => String(part).padStart(2, "0")).join("-");
  return { from: fmt(from), to: fmt(to) };
}
```

**[PDF live totals](frontend/src/features/Report/hooks/useReports.js#L175)**

```javascript
      if (rt === "consolidated") {
        const [profile, counts] = await Promise.all([
          getSupervisorProfile(), reportService.getSupervisorSummary({ from_date: f, to_date: t }),
        ]);
        reportService.exportPdf(f, t, profile, counts);
        toast("Consolidated PDF report downloaded successfully.");
        return;
      }
```

**[CSV live totals](frontend/src/features/Report/hooks/useReports.js#L198)**

```javascript
      if (rt === "consolidated") {
        const [profile, counts] = await Promise.all([
          getSupervisorProfile(), reportService.getSupervisorSummary({ from_date: f, to_date: t }),
        ]);
        reportService.exportExcel(f, t, profile, counts);
        toast("Consolidated Excel (CSV) report downloaded successfully.");
        return;
      }
```

- Defaults to the last 30 days. Consolidated exports fetch the current supervisor profile and fresh totals for the selected dates.

### [frontend/src/features/Report/components/SupervisorBanner.jsx](frontend/src/features/Report/components/SupervisorBanner.jsx#L23)

**[Banner volunteer total](frontend/src/features/Report/components/SupervisorBanner.jsx#L23)**

```jsx
  const teamTotal = summary?.team_total;
```

**[Rendered banner count](frontend/src/features/Report/components/SupervisorBanner.jsx#L49)**

```jsx
            <div className="rep-sub1">
              {dept} · {teamTotal ?? "—"} volunteer{teamTotal === 1 ? "" : "s"}
            </div>
```

- Shows the report team's mapped volunteer total from `team_total`.

### [frontend/src/components/common/RecordDetailsModal.jsx](frontend/src/components/common/RecordDetailsModal.jsx#L258)

**[Protected attachment viewer](frontend/src/components/common/RecordDetailsModal.jsx#L256)**

```jsx
          {/* Attachments Section */}
          <div className="flex flex-col gap-2 pt-2 border-t border-slate-200">
            <AttachmentViewer attachments={attachments} title="Record Attachments" requireTeamAccess />
          </div>
```

- Enables protected attachment access in the supervisor verification dialog.

### [frontend/src/components/common/AttachmentViewer.jsx](frontend/src/components/common/AttachmentViewer.jsx#L14)

**[Authenticated file request](frontend/src/components/common/AttachmentViewer.jsx#L14)**

```jsx
async function fetchAttachment(url, signal) {
  const token = getSession()?.token || localStorage.getItem("oh_token");
  const headers = token ? { Authorization: `Bearer ${token}` } : {};
  const response = await fetch(url, { headers, signal });
  if (!response.ok) throw new Error("Could not access attachment.");
  return response.blob();
}
```

**[Preview cleanup](frontend/src/components/common/AttachmentViewer.jsx#L49)**

```jsx
    return () => {
      controller.abort();
      urls.forEach((url) => URL.revokeObjectURL(url));
    };
  }, [attachments, requireTeamAccess]);
```

**[Protected download request](frontend/src/components/common/AttachmentViewer.jsx#L95)**

```jsx
  const handleDownload = async (att) => {
    try {
      const blob = await fetchAttachment(requireTeamAccess ? attachmentUrl(att) : getMediaUrl(att));
      const url = window.URL.createObjectURL(blob);
```

- Fetches protected previews and downloads with the signed-in user's bearer token. Releases temporary preview URLs when they are cleaned up.

### [frontend/index.html](frontend/index.html#L18)

**[Remaining map scripts](frontend/index.html#L18)**

```html
<!-- India GeoJSON layers for national and supervisor maps -->
<script src="/assets/js/india-geo.js"></script>
<script src="/assets/js/india-rivers.js"></script>
<script src="/assets/js/districts-geo.js"></script>
<script src="/assets/js/sup-geo.js"></script>
```

**Removed mock roster script**

```diff
-<script src="/assets/js/cohv-data.js?v=1"></script>
```

- Removes the mock roster script from the page. The two copies at `frontend/assets/cohv-data.js` and `frontend/public/assets/js/cohv-data.js` were deleted.

## Scope

These changes require no database migration or volunteer reassignment. Standalone legacy volunteer profile routes can still return profiles by ID outside the supervisor portal. [Legacy profile route](backend/app/modules/volunteers/router.py#L385)
