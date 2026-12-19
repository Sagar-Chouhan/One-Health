import { useCallback, useEffect, useMemo, useState } from "react";
import { Link, useOutletContext } from "react-router-dom";
import { useApiQuery } from "../../../store/api.js";
import { districtProfile, supervisorChartRows, useDistrictTeamQuery } from "../api.js";
import DistrictPage from "../components/DistrictPage.jsx";
import AtAGlanceTiles from "../../cohv-module/Supervisor/components/AtAGlanceTiles.jsx";
import DataMapSection from "../../cohv-module/Supervisor/components/DataMapSection.jsx";
import PerformanceKPIs from "../../cohv-module/Supervisor/components/PerformanceKPIs.jsx";
import ApprovalsReportsJump from "../../cohv-module/Supervisor/components/ApprovalsReportsJump.jsx";
import VolunteerPerformanceChart from "../../cohv-module/Supervisor/components/VolunteerPerformanceChart.jsx";
import { getSupervisorGeoData, normalizeSupervisorVolunteers } from "../../cohv-module/Supervisor/service.js";

const DEFAULT_METRICS = { events: true, referrals: true, samples: true, awareness: true, imparted: true, attended: true };

export default function DistrictDashboard() {
  const account = useOutletContext();
  const summary = useApiQuery("/api/district/me/summary", {}, { auth: true, refetchOnFocus: true });
  const team = useDistrictTeamQuery(undefined, { refetchOnFocus: true });
  const supervisors = useApiQuery("/api/district/me/supervisor-performance", {}, { auth: true, refetchOnFocus: true });
  const [geo, setGeo] = useState(null);
  const [metrics, setMetrics] = useState(DEFAULT_METRICS);
  const profile = useMemo(() => districtProfile(account), [account]);
  const volunteers = useMemo(() => normalizeSupervisorVolunteers(team.data || []), [team.data]);
  const supervisorRows = useMemo(() => supervisorChartRows(supervisors.data), [supervisors.data]);
  const toggleMetric = useCallback((key) => setMetrics((previous) => {
    if (previous[key] && Object.values(previous).filter(Boolean).length === 1) return previous;
    return { ...previous, [key]: !previous[key] };
  }), []);
  useEffect(() => {
    let active = true;
    getSupervisorGeoData().then((data) => { if (active) setGeo(data); }).catch(() => { /* Activity remains available without boundaries. */ });
    return () => { active = false; };
  }, []);
  const error = summary.error || team.error || supervisors.error;
  const refresh = () => { summary.refetch(); team.refetch(); supervisors.refetch(); };
  return <DistrictPage title="District Nodal Dashboard" active="district-dashboard" actions={<button className="fbtn" onClick={refresh} disabled={summary.isFetching || team.isFetching || supervisors.isFetching}>Refresh data</button>}>
    {error && <div className="district-error" role="alert"><p>{error.message || "Some district data could not be loaded."}</p><button className="fbtn" onClick={() => { summary.refetch(); team.refetch(); supervisors.refetch(); }}>Retry</button></div>}
    <section className="sup-section"><div className="sec-h"><h2>At a Glance</h2><span>What needs attention across your district</span></div>
      <AtAGlanceTiles summary={summary.data} teamMetric={{ label: "Supervisors in district", value: summary.data?.supervisor_total, description: "In your district", to: "/district-team" }} approvalsPath="/district-approvals" reportsPath="/district-reports" />
      <div className="district-stats">{[
        ["Supervisors", summary.data?.supervisor_total], ["Active supervisors", summary.data?.active_supervisors],
        ["District volunteers", summary.data?.team_total], ["Unassigned volunteers", summary.data?.unassigned_volunteers],
      ].map(([label, count]) => <Link key={label} to={label.includes("volunteers") ? "/district-team?view=volunteers" : "/district-team"}><span>{label}</span><strong>{count ?? "—"}</strong></Link>)}</div>
    </section>
    <section className="sup-section"><div className="sec-h"><h2>Where your team works</h2><span>Volunteer activity across {account.district_name}</span></div>
      {!team.error && <DataMapSection profile={profile} volunteers={volunteers} geoData={geo} shownMetrics={metrics} onToggleMetric={toggleMetric} isLoading={team.isFetching} />}
    </section>
    <section className="sup-section"><div className="sec-h"><h2>Supervisor performance</h2><Link to="/district-team">View supervisor details →</Link></div>
      <p className="district-muted">Each supervisor’s activity is aggregated from volunteers in this district. Supervisors with no activity are included.</p>
      <VolunteerPerformanceChart entityLabel="Supervisor" detectOutliers={false} volunteers={supervisorRows} shownMetrics={metrics} onToggleMetric={toggleMetric} isLoading={supervisors.isLoading} error={supervisors.error?.message} onRetry={supervisors.refetch} />
    </section>
    <section className="sup-section"><div className="sec-h"><h2>Performance &amp; KPIs</h2><span>District totals across all departments</span></div><PerformanceKPIs summary={summary.data} /></section>
    <section className="sup-section"><div className="sec-h"><h2>Approvals &amp; Reports</h2><span>District registration, alert and verification status</span></div><ApprovalsReportsJump approvalsPath="/district-approvals" reportsPath="/district-reports" /></section>
  </DistrictPage>;
}
