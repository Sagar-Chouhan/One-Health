import React, { useRef, useState, useCallback } from "react";
import SupervisorMap from "./SupervisorMap.jsx";
import VolunteerPerformanceChart from "./VolunteerPerformanceChart.jsx";
import VolunteerListingModal from "./VolunteerListingModal.jsx";
import { exportVolunteersCSV, METRICS } from "@/features/cohv-module/Supervisor/service.js";

export default function DataMapSection({
  profile,
  volunteers,
  geoData,
  shownMetrics,
  onToggleMetric,
  isLoading = false
}) {
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [selectedVolunteer, setSelectedVolunteer] = useState("all");
  const chartRef = useRef(null);

  const p = profile || {};
  const teamLength = (volunteers || []).length;
  const location = [p.district, p.state].filter(Boolean).join(" · ");
  const exportArea = ([p.district, p.state].filter(Boolean).join("-") || "team").replace(/[^\p{L}\p{N}-]+/gu, "-");

  const handleExcelExport = useCallback(() => {
    if (isLoading || !volunteers?.length) return;
    const activeMetricsList = METRICS.filter((m) => shownMetrics[m.k]);
    exportVolunteersCSV(volunteers, activeMetricsList, `volunteer-performance-${exportArea}.csv`);
  }, [volunteers, shownMetrics, exportArea, isLoading]);

  const handleImageExport = useCallback(() => {
    if (isLoading || !volunteers?.length) return;
    if (chartRef.current?.exportImage) {
      chartRef.current.exportImage(`volunteer-chart-${exportArea}.png`);
    }
  }, [exportArea, isLoading, volunteers]);

  return (
    <section id="sec-map" className="sup-view" aria-label="Data Map and Activity Breakdown">
      <div className="map-h">
        <div className="sup-view-h" style={{ margin: 0 }}>
          <h2>
            Data Map
            <span id="map-sub" className="scope-inline">
              {location}
            </span>
          </h2>
        </div>

        <div className="vh-actions">
          <button
            type="button"
            className="fbtn"
            id="v-more"
            onClick={() => setIsModalOpen(true)}
          >
            View more
          </button>
          <button
            type="button"
            className="fbtn"
            id="v-xlsx"
            disabled={isLoading || !teamLength}
            onClick={handleExcelExport}
          >
            Excel
          </button>
          <button
            type="button"
            className="fbtn"
            id="v-img"
            disabled={isLoading || !teamLength}
            onClick={handleImageExport}
          >
            Image
          </button>
        </div>
      </div>

      {/* Scope line chips */}
      <div className="sup-filters" id="scope-line">
        <span className="scope-pill">
          <b>{p.title || "Supervisor"}</b>{p.pillarLabel && ` · ${p.pillarLabel}`}
        </span>
        {location && <span className="scope-pill">{location}</span>}
        <span className="scope-pill">
          {teamLength} {teamLength === 1 ? "volunteer" : "volunteers"}
        </span>
      </div>

      {/* Split view: Map on left, Stacked Horizontal Bar Chart on right */}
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
      </div>

      {/* Full listing modal */}
      <VolunteerListingModal
        isOpen={isModalOpen}
        onClose={() => setIsModalOpen(false)}
        volunteers={volunteers}
        shownMetrics={shownMetrics}
        onSelectVolunteer={(v) => setSelectedVolunteer(v.id || v.name)}
      />
    </section>
  );
}
