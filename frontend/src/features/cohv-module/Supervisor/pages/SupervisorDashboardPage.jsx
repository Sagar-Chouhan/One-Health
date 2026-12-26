import React, { useEffect, useState, useCallback, useMemo } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useDispatch } from "react-redux";
import { apiAuthPost } from "@/lib/api.js";
import { ShellTop, ShellBottom } from "@/shell/Shell.jsx";
import { Icon } from "@/lib/icons.jsx";
import AtAGlanceTiles from "@/features/cohv-module/Supervisor/components/AtAGlanceTiles.jsx";
import DataMapSection from "@/features/cohv-module/Supervisor/components/DataMapSection.jsx";
import PerformanceKPIs from "@/features/cohv-module/Supervisor/components/PerformanceKPIs.jsx";
import ApprovalsReportsJump from "@/features/cohv-module/Supervisor/components/ApprovalsReportsJump.jsx";
import {
  getSupervisorGeoData,
  normalizeSupervisorProfile,
  normalizeSupervisorVolunteers,
} from "@/features/cohv-module/Supervisor/service.js";
import { api, getRequestArgs, useApiQuery } from "@/store/api.js";
import "@/features/cohv-module/Supervisor/supervisor.css";

export default function SupervisorDashboardPage() {
  const navigate = useNavigate();
  const dispatch = useDispatch();
  const profileQuery = useApiQuery("/api/supervisors/me", {}, { auth: true });
  const summaryQuery = useApiQuery("/api/supervisors/me/summary", {}, { auth: true });
  const teamQuery = useApiQuery("/api/supervisors/me/team", {}, { auth: true });
  const profile = useMemo(() => normalizeSupervisorProfile(profileQuery.data), [profileQuery.data]);
  const volunteers = useMemo(() => normalizeSupervisorVolunteers(teamQuery.data), [teamQuery.data]);
  const summary = summaryQuery.data;
  const [geoData, setGeoData] = useState(null);
  const loading = profileQuery.isLoading || summaryQuery.isLoading || teamQuery.isLoading;
  const loadError = profileQuery.isError || summaryQuery.isError || teamQuery.isError;

  // Synchronized metrics visibility for both map and chart
  const [shownMetrics, setShownMetrics] = useState({
    events: true,
    referrals: true,
    samples: true,
    awareness: true,
    imparted: true,
    attended: true,
  });

  const handleToggleMetric = useCallback((key) => {
    setShownMetrics((prev) => {
      const nextVal = !prev[key];
      const currentActiveCount = Object.values(prev).filter(Boolean).length;
      // Do not allow turning off the very last active metric
      if (!nextVal && currentActiveCount <= 1) {
        return prev;
      }
      return { ...prev, [key]: nextVal };
    });
  }, []);

  useEffect(() => {
    let alive = true;

    getSupervisorGeoData().then((geo) => {
      if (alive) setGeoData(geo);
    }).catch((error) => console.error("Error loading map boundaries:", error));
    return () => {
      alive = false;
    };
  }, []);

  const p = profile || {};
  const teamCount = summary?.team_total;

  const cleanTitle = useMemo(() => {
    const rawTitle = p.title || p.designation || "";
    return p.name && rawTitle.includes(p.name)
      ? rawTitle.replace(p.name, "").replace(/^\s*[·\-–—,]\s*/, "").trim()
      : rawTitle;
  }, [p.name, p.title, p.designation]);

  const scopeText = useMemo(() => {
    return [p.district, p.state]
      .filter(Boolean)
      .join(", ");
  }, [p.district, p.state]);

  return (
    <>
      <ShellTop mode="supervisor" active="sup-dashboard" />

      {/* Top Peach Banner matching Screenshot 2 */}
      <section className="band" style={{ padding: "12px 0 14px", backgroundColor: "#faeee5" }}>
        <div className="wrap band-slim" style={{ maxWidth: "100%", width: "100%", padding: "0 clamp(16px, 2.5vw, 36px)", boxSizing: "border-box" }}>
          <div className="band-top" style={{ marginBottom: "4px" }}>
            <ol className="crumb" aria-label="Breadcrumb" style={{ margin: 0 }}>
              <li>
                <Link to="/supervisor-dashboard" aria-label="Dashboard">
                  <Icon name="home" />
                </Link>
              </li>
              <li aria-hidden="true">
                <Icon name="chev" />
              </li>
              <li aria-current="page">Supervisor dashboard</li>
            </ol>
          </div>

          <div className="title" style={{ marginTop: "4px" }}>
            <h1 style={{ fontSize: "1.75rem", fontWeight: "800", color: "#1e293b", margin: 0, lineHeight: 1.2 }}>
              COHV Supervisor Dashboard
            </h1>
          </div>

          {/* Info Sub-banner inside peach band matching Screenshot 2 */}
          {p.name && (
            <div className="showing" style={{ margin: "8px 0 0 0", fontSize: "0.85rem", color: "#475569" }}>
              <Icon name="info" />
              <span>
                Showing <b>{p.name}</b>
                {cleanTitle ? <> · <b>{cleanTitle}</b></> : null}
                {p.pillarLabel ? <> · <b>{p.pillarLabel}</b></> : null}
                {" · "}
                <b>{teamCount} {teamCount === 1 ? "volunteer" : "volunteers"}</b>
                {scopeText ? <> · <b>{scopeText}</b></> : null}
              </span>
            </div>
          )}
        </div>
      </section>

      {/* Main Full-Width Content */}
      <main className="wrap content" id="main" style={{ maxWidth: "100%", width: "100%", margin: "0", padding: "16px clamp(16px, 2.5vw, 36px) 36px", boxSizing: "border-box" }}>
        {loadError ? <p role="alert">Unable to load the supervisor dashboard. Refresh to try again.</p> : <>
        {(summary?.unseen_received_alerts || 0) > 0 && (
          <div
            role="status"
            style={{
              display: "flex",
              flexWrap: "wrap",
              alignItems: "center",
              justifyContent: "space-between",
              gap: "12px",
              marginBottom: "16px",
              padding: "11px 16px",
              borderRadius: "12px",
              border: "1px solid #bfdbfe",
              background: "#eff6ff",
              color: "#1e3a8a",
              fontSize: "0.84rem",
            }}
          >
            <div style={{ display: "flex", alignItems: "center", gap: "8px", fontWeight: "600" }}>
              <Icon name="siren" className="w-4 h-4 shrink-0 text-blue-700" />
              <span>
                <b>{summary.unseen_received_alerts}</b> new{" "}
                {summary.unseen_received_alerts === 1 ? "alert" : "alerts"} escalated from another department{" "}
                {summary.unseen_received_alerts === 1 ? "needs" : "need"} your attention.
              </span>
            </div>
            <button
              type="button"
              onClick={async () => {
                try {
                  await apiAuthPost("/api/supervisors/me/alerts/mark-seen", {});
                  dispatch(
                    api.util.updateQueryData(
                      "getRequest",
                      getRequestArgs("/api/supervisors/me/summary", {}, true),
                      (draft) => {
                        if (draft) draft.unseen_received_alerts = 0;
                      }
                    )
                  );
                } catch {
                  // Navigate even if mark-seen request fails transiently.
                }
                navigate("/supervisor-approvals?seg=alerts&filter=received");
              }}
              style={{
                display: "inline-flex",
                alignItems: "center",
                gap: "4px",
                padding: "5px 12px",
                borderRadius: "8px",
                border: "none",
                background: "#1d4ed8",
                color: "#ffffff",
                fontWeight: "700",
                fontSize: "0.78rem",
                cursor: "pointer",
                whiteSpace: "nowrap",
              }}
            >
              View received →
            </button>
          </div>
        )}
        {/* Section 1: At a Glance */}
        <section aria-label="At a Glance" className="sup-section">
          <div className="sec-h">
            <h2>At a Glance</h2>
            <span>What needs your attention on your team</span>
          </div>
          <AtAGlanceTiles summary={summary} />
        </section>

        {/* Section 2: Where your team works (Data Map kept as is) */}
        <section aria-label="Where your team works" className="sup-section">
          <div className="sec-h">
            <h2>Where your team works</h2>
            <span>Field activity by state and district</span>
          </div>
          <DataMapSection
            profile={profile}
            volunteers={volunteers}
            geoData={geoData}
            shownMetrics={shownMetrics}
            onToggleMetric={handleToggleMetric}
            isLoading={loading}
          />
        </section>

        {/* Section 3: Performance & KPIs */}
        <section aria-label="Performance and KPIs" className="sup-section">
          <div className="sec-h">
            <h2>Performance &amp; KPIs</h2>
            <span>Your team's totals — the indicators the volunteers see in their app</span>
          </div>
          <PerformanceKPIs summary={summary} />
        </section>

        {/* Section 4: Approvals & Reports */}
        <section aria-label="Approvals and Reports" className="sup-section">
          <div className="sec-h">
            <h2>Approvals &amp; Reports</h2>
            <span>Review and sign off your team's work</span>
          </div>
          <ApprovalsReportsJump />
        </section>
        </>}
      </main>

      <ShellBottom mode="supervisor" />
    </>
  );
}
