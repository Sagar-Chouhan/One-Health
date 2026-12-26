import { useCallback, useEffect, useMemo, useState } from "react";
import { Link } from "react-router-dom";
import { useApiQuery } from "@/store/api.js";
import { normalizeSupervisorVolunteers, getSupervisorGeoData } from "@/features/cohv-module/Supervisor/service.js";
import AtAGlanceTiles from "@/features/cohv-module/Supervisor/components/AtAGlanceTiles.jsx";
import DataMapSection from "@/features/cohv-module/Supervisor/components/DataMapSection.jsx";
import PerformanceKPIs from "@/features/cohv-module/Supervisor/components/PerformanceKPIs.jsx";
import ApprovalsReportsJump from "@/features/cohv-module/Supervisor/components/ApprovalsReportsJump.jsx";
import VolunteerPerformanceChart from "@/features/cohv-module/Supervisor/components/VolunteerPerformanceChart.jsx";
import DistrictPage from "@/features/district-module/components/DistrictPage.jsx";
import { stateProfile, supervisorChartRows, useStateTeamQuery, usePortal } from "@/features/state-module/api.js";

const DEFAULT_METRICS = { events: true, referrals: true, samples: true, awareness: true, imparted: true, attended: true };

export default function StateDashboard() {
  const { account, mode, prefix, apiBase, scope, area } = usePortal();
  const summary = useApiQuery(`${apiBase}/summary`, scope, { auth: true, refetchOnFocus: true });
  const team = useStateTeamQuery({ portalMode: mode, ...scope }, { refetchOnFocus: true });
  const supervisors = useApiQuery(`${apiBase}/supervisor-performance`, scope, { auth: true, refetchOnFocus: true });
  const [geo, setGeo] = useState(null);
  const [metrics, setMetrics] = useState(DEFAULT_METRICS);
  const [exporting, setExporting] = useState("");
  const [exportError, setExportError] = useState("");
  const profile = useMemo(() => stateProfile(account), [account]);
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
  const retryData = () => { summary.refetch(); team.refetch(); supervisors.refetch(); };
  const canExport = summary.currentData && team.currentData && supervisors.currentData && !error && !summary.isFetching && !team.isFetching && !supervisors.isFetching;
  const exportData = async (format) => {
    if (!canExport || exporting) return;
    setExporting(format); setExportError("");
    const snapshot = { account, summary: summary.currentData, supervisors: supervisors.currentData, volunteers: team.currentData };
    try {
      const exporter = await import("@/features/nohm-module/dashboardExport.js");
      const data = exporter.buildDashboardExport(snapshot);
      if (format === "csv") exporter.exportDashboardCsv(data);
      else await exporter.exportDashboardPdf(data);
    } catch (reason) { setExportError(reason.message || "Unable to export dashboard data."); }
    finally { setExporting(""); }
  };
  const exportActions = mode === "nohm" ? <>
    <button type="button" className="fbtn" disabled={!canExport || Boolean(exporting)} onClick={() => exportData("csv")}>Export CSV</button>
    <button type="button" className="fbtn" disabled={!canExport || Boolean(exporting)} onClick={() => exportData("pdf")}>Export PDF</button>
  </> : null;
  const scopeLabel = mode === "nohm" ? area : account.state_name;
  return <DistrictPage mode={mode} title={mode === "nohm" ? "NOHM / NCDC Dashboard" : "State Nodal Dashboard"} active={`${prefix}-dashboard`} filterActions={exportActions}>
    {exporting && <p role="status" className="district-report-notice">Preparing {exporting.toUpperCase()} export for {scopeLabel}…</p>}
    {exportError && <p role="alert" className="district-error">{exportError}</p>}
    {error && <div className="district-error" role="alert"><p>{error.message || "Some portal data could not be loaded."}</p><button className="fbtn" onClick={retryData}>Retry</button></div>}
    <section className="sup-section"><div className="sec-h"><h2>At a Glance</h2><span>What needs attention across {area}</span></div>
      <AtAGlanceTiles summary={summary.data} teamMetric={{ label: "Total volunteers", value: summary.data?.team_total, description: scopeLabel, to: `/${prefix}-team?view=volunteers` }} approvalsPath={`/${prefix}-approvals`} reportsPath={`/${prefix}-reports`} />
      <div className="district-stats">{[
        ["Supervisors", summary.data?.supervisor_total], ["Active supervisors", summary.data?.active_supervisors],
      ].map(([label, count]) => <Link key={label} to={`/${prefix}-team`}><span>{label}</span><strong>{count ?? "—"}</strong></Link>)}</div>
    </section>
    <section className="sup-section"><div className="sec-h"><h2>Where your team works</h2><span>Volunteer activity across {scopeLabel}</span></div>
      {!team.error && <DataMapSection profile={profile} volunteers={volunteers} geoData={geo} shownMetrics={metrics} onToggleMetric={toggleMetric} isLoading={team.isFetching} />}
    </section>
    <section className="sup-section"><div className="sec-h"><h2>Supervisor performance</h2><Link to={`/${prefix}-team`}>View supervisor details →</Link></div>
      <p className="district-muted">Each supervisor’s activity is aggregated from volunteers across {area}. Supervisors with no activity are included.</p>
      <VolunteerPerformanceChart entityLabel="Supervisor" detectOutliers={false} volunteers={supervisorRows} shownMetrics={metrics} onToggleMetric={toggleMetric} isLoading={supervisors.isLoading} error={supervisors.error?.message} onRetry={supervisors.refetch} />
    </section>
    <section className="sup-section"><div className="sec-h"><h2>Performance &amp; KPIs</h2><span>Totals across all departments · {scopeLabel}</span></div><PerformanceKPIs summary={summary.data} /></section>
    <section className="sup-section"><div className="sec-h"><h2>Approvals &amp; Reports</h2><span>Registration, alert and verification status</span></div><ApprovalsReportsJump approvalsPath={`/${prefix}-approvals`} reportsPath={`/${prefix}-reports`} /></section>
  </DistrictPage>;
}
