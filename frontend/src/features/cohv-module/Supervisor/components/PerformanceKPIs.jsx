import React, { useMemo } from "react";
import { getPerformanceKPIs } from "@/features/cohv-module/Supervisor/service.js";
import { Icon } from "@/lib/icons.jsx";

const KPI_COLOR_CLASSES = [
  "kpi-blue",
  "kpi-peach",
  "kpi-purple",
  "kpi-yellow",
  "kpi-emerald",
  "kpi-teal",
  "kpi-cyan",
  "kpi-pink"
];

const PerformanceKPIs = React.memo(function PerformanceKPIs({ summary }) {
  const kpis = useMemo(() => getPerformanceKPIs(summary), [summary]);

  return (
    <div className="sup-kpi-grid" role="region" aria-label="Performance indicators and KPIs">
      {kpis.map((kpi, idx) => (
        <div key={idx} className={`sup-kpi-card ${KPI_COLOR_CLASSES[idx % KPI_COLOR_CLASSES.length]}`}>
          <div className="kpi-hdr">
            <Icon name={kpi.icon || "pin"} className="kpi-ico" />
            <span className="kpi-lbl">{kpi.label}</span>
          </div>
          <div className="kpi-val">{Number(kpi.value || 0).toLocaleString("en-IN")}</div>
        </div>
      ))}
    </div>
  );
});

export default PerformanceKPIs;
