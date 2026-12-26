import { useState } from "react";
import { useSearchParams } from "react-router-dom";
import { useApiQuery } from "@/store/api.js";
import DistrictPage from "@/features/district-module/components/DistrictPage.jsx";
import DistrictTable, { Status } from "@/features/district-module/components/DistrictTable.jsx";
import PersonDetails from "@/features/district-module/components/PersonDetails.jsx";
import { usePortal } from "@/features/state-module/api.js";
import { formatDateDMY, formatDateTimeDMY } from "@/lib/dateFormat.js";

const SECTIONS = [
  { key: "regs", label: "COHV registrations", resource: "registrations", count: "pending_approvals" },
  { key: "alerts", label: "Alert escalations", resource: "alerts", count: "open_alerts" },
  { key: "verify", label: "Record verification", resource: "verifications", count: "awaiting_verification" },
];

export default function StateApprovals() {
  const { mode, prefix, apiBase, scope, area } = usePortal();
  const [params, setParams] = useSearchParams();
  const [person, setPerson] = useState(null);
  const section = SECTIONS.find((tab) => tab.key === params.get("seg")) || SECTIONS[0];
  const page = Math.max(1, Number(params.get("page")) || 1);
  const status = params.get("status") ?? "PENDING";
  const summary = useApiQuery(`${apiBase}/summary`, scope, { auth: true });
  const query = useApiQuery(`${apiBase}/${section.resource}`, {
    ...scope, page, page_size: 25, ...(section.key === "regs" ? { status } : {}),
  }, { auth: true });
  const identity = { key: "volunteer_name", label: "Volunteer", render: (row) => <><b>{row.volunteer_name}</b><small>{row.volunteer_code}</small></> };
  const columns = section.key === "regs" ? [identity, { key: "district_name", label: "District" }, { key: "department_name", label: "Department" }, { key: "supervisor_name", label: "Supervisor" }, { key: "village_name", label: "Village" }, { key: "status", label: "Status", render: (row) => <Status value={row.status} /> }, { key: "details", label: "Details", render: (row) => <button className="fbtn" onClick={() => setPerson(row)}>View details</button> }] : section.key === "alerts" ? [
    { key: "alert_name", label: "Alert", render: (row) => <><b>{row.alert_name}</b><small>{row.alert_code}</small></> }, identity, { key: "district_name", label: "District" },
    { key: "raised_at", label: "Raised at", render: (row) => <span style={{ whiteSpace: "nowrap" }}>{formatDateTimeDMY(row.captured_at || row.created_at)}</span> },
    { key: "severity", label: "Severity" }, { key: "current_stage", label: "Stage", render: (row) => <div style={{ display: "flex", flexDirection: "column", gap: 3, alignItems: "flex-start" }}><span>{String(row.current_stage || "—").replaceAll("_", " ")}</span>{row.escalated_to_nodal && <span className="district-status" style={{ background: "#fff1f2", color: "#be123c", borderColor: "#fecdd3" }}>Escalated</span>}</div> }, { key: "current_owner", label: "Current owner" },
    { key: "closure_status", label: "Status", render: (row) => <Status value={row.closure_status} /> }, { key: "description", label: "Description" },
  ] : [
    { key: "record_code", label: "Record ID" }, identity, { key: "district_name", label: "District" },
    { key: "record_type", label: "Type", render: (row) => row.record_type.replaceAll("_", " ") }, { key: "record_date", label: "Date", render: (row) => formatDateDMY(row.record_date) },
    { key: "verification_status", label: "Status", render: (row) => <div style={{ display: "flex", flexDirection: "column", gap: 3, alignItems: "flex-start" }}><Status value={row.verification_status} />{row.escalated_to_nodal && <span className="district-status" style={{ background: "#fff1f2", color: "#be123c", borderColor: "#fecdd3" }}>Escalated</span>}</div> },
  ];
  if (mode === "nohm") columns.splice(section.key === "alerts" ? 2 : 1, 0, { key: "state_name", label: "State / UT" });
  return <DistrictPage mode={mode} title="Approvals" active={`${prefix}-approvals`}>
    <nav className="district-tabs" aria-label="Approval sections">{SECTIONS.map((tab) => <button key={tab.key} className={tab.key === section.key ? "active" : ""} aria-current={tab.key === section.key ? "page" : undefined} onClick={() => { setPerson(null); setParams({ seg: tab.key }); }}>{tab.label}<span>{summary.data?.[tab.count] ?? "—"}</span></button>)}</nav>
    <div className="district-toolbar"><p className="district-muted">Registration, escalation and verification status across {area}.</p>{section.key === "regs" && <label>Status<select value={status} onChange={(event) => setParams({ seg: "regs", status: event.target.value })}><option value="">All Status</option>{["PENDING", "ACTIVE", "INACTIVE", "SUSPENDED", "REJECTED"].map((value) => <option key={value}>{value}</option>)}</select></label>}</div>
    <DistrictTable columns={columns} rows={query.currentData?.data || []} rowKey={(row) => row.volunteer_id && section.key === "regs" ? row.volunteer_id : row.alert_id || `${row.record_type}-${row.record_id}`}
      loading={query.isFetching} error={query.error} onRetry={query.refetch} page={page} total={query.currentData?.total || 0} onPage={(value) => setParams({ ...Object.fromEntries(params), page: String(value) })} />
    {person && <PersonDetails person={person} onClose={() => setPerson(null)} />}
  </DistrictPage>;
}
