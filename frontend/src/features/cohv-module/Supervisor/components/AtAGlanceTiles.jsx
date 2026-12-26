import React from "react";
import { Link } from "react-router-dom";
import { Icon } from "../../../../lib/icons.jsx";

const AtAGlanceTiles = React.memo(function AtAGlanceTiles({ summary, teamMetric, approvalsPath = "/supervisor-approvals", reportsPath = "/supervisor-reports" }) {
  const s = summary || {};

  return (
    <div className="sup-glance-grid" role="region" aria-label="At a glance metrics">
      {/* 1. Team count for the current portal */}
      <div className="sup-glance-card card-green">
        <div className="card-top">
          <div className="card-hdr">
            <Icon name="users" className="card-ico" />
            <span>{teamMetric?.label || "COHVs supervised"}</span>
          </div>
          <Icon name="info" className="info-ico" />
        </div>
        <div className="card-val">{(teamMetric ? teamMetric.value : s.active_count) ?? "—"}</div>
        <div className="card-sub">{teamMetric?.description || "In your team"}</div>
        {teamMetric?.to ? <Link to={teamMetric.to} className="card-link">Open</Link> : <a href="#sec-map" className="card-link">
          Open
        </a>}
      </div>

      {/* 2. Awaiting verification (Light blue card) */}
      <div className="sup-glance-card card-blue">
        <div className="card-top">
          <div className="card-hdr">
            <Icon name="clock" className="card-ico" />
            <span>Awaiting verification</span>
          </div>
          <Icon name="info" className="info-ico" />
        </div>
        <div className="card-val">{s.awaiting_verification ?? "—"}</div>
        <div className="card-sub">Records to verify</div>
        <Link to={`${approvalsPath}?seg=verify`} className="card-link">
          Open
        </Link>
      </div>

      {/* 3. Open alerts (Light peach card) */}
      <div className="sup-glance-card card-peach">
        <div className="card-top">
          <div className="card-hdr">
            <Icon name="siren" className="card-ico" />
            <span>Open alerts</span>
          </div>
          <Icon name="info" className="info-ico" />
        </div>
        <div className="card-val">{s.open_alerts ?? "—"}</div>
        <div className="card-sub">
          {(s.received_alerts || 0) > 0
            ? `${s.own_open_alerts ?? 0} own · ${s.received_alerts} from other depts`
            : "Need escalation"}
        </div>
        <Link
          to={
            (s.received_alerts || 0) > 0 && (s.own_open_alerts || 0) === 0
              ? `${approvalsPath}?seg=alerts&filter=received`
              : `${approvalsPath}?seg=alerts`
          }
          className="card-link"
        >
          Open
        </Link>
      </div>

      {/* 4. Pending COHV approvals (Light purple card) */}
      <div className="sup-glance-card card-purple">
        <div className="card-top">
          <div className="card-hdr">
            <Icon name="shield-check" className="card-ico" />
            <span>Pending COHV approvals</span>
          </div>
          <Icon name="info" className="info-ico" />
        </div>
        <div className="card-val">{s.pending_approvals ?? "—"}</div>
        <div className="card-sub">Pending COHV approvals</div>
        <Link to={`${approvalsPath}?seg=regs`} className="card-link">
          Open
        </Link>
      </div>

      {/* 5. Referrals to follow up (Light yellow card) */}
      <div className="sup-glance-card card-yellow">
        <div className="card-top">
          <div className="card-hdr">
            <Icon name="share" className="card-ico" />
            <span>Referrals to follow up</span>
          </div>
          <Icon name="info" className="info-ico" />
        </div>
        <div className="card-val">{s.referrals_followup ?? "—"}</div>
        <div className="card-sub">Awaiting follow-up</div>
        <Link to={`${reportsPath}?tab=referrals`} className="card-link">
          Open
        </Link>
      </div>
    </div>
  );
});

export default AtAGlanceTiles;
