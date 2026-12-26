import { useEffect, useRef } from "react";
import { Link } from "react-router-dom";
import { METRICS } from "@/features/cohv-module/Supervisor/service.js";
import { Status } from "./DistrictTable.jsx";

export default function PersonDetails({ person, supervisor, onClose }) {
  const dialog = useRef(null);
  useEffect(() => { const element = dialog.current; element.showModal(); return () => element.close(); }, []);
  const fields = supervisor ? [
    ["Supervisor ID", person.supervisor_code], ["Designation", person.designation], ["Department", person.department_name],
    ["Email", person.email], ["Block", person.block_name], ["Volunteers", person.team_total],
    ["Active volunteers", person.active_volunteers], ["Pending approvals", person.pending_approvals],
    ["Awaiting verification", person.awaiting_verification], ["Verified records", person.verified_records],
  ] : [
    ["COHV ID", person.volunteer_code], ["Designation", person.designation], ["Department", person.department_name],
    ["Supervisor", person.supervisor_name || "Unassigned"], ["Supervisor ID", person.supervisor_code],
    ["Village", person.village_name], ["Block", person.block_name], ["District", person.district_name], ["State", person.state_name],
  ];
  return <dialog ref={dialog} className="district-dialog" aria-labelledby="district-person-title" onCancel={(event) => { event.preventDefault(); onClose(); }}>
    <header><div><h2 id="district-person-title">{supervisor ? person.supervisor_name : person.volunteer_name}</h2><Status value={supervisor ? person.is_active : person.status} /></div><button className="fbtn" onClick={onClose} aria-label="Close details">Close</button></header>
    <dl className="district-details">{fields.map(([label, value]) => <div key={label}><dt>{label}</dt><dd>{value ?? "—"}</dd></div>)}</dl>
    <h3 className="district-detail-heading">Activity breakdown</h3><div className="district-activity">{METRICS.map((metric) => <div key={metric.k}><strong>{person.activity?.[metric.k] ?? 0}</strong><span>{metric.l}</span></div>)}</div>
    {supervisor && <footer><Link className="district-primary" to={`/district-team?view=volunteers&supervisor_id=${person.supervisor_id}`} onClick={onClose}>View this supervisor’s volunteers</Link></footer>}
  </dialog>;
}
