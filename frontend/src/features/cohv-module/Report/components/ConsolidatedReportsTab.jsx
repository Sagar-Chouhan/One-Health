import React from "react";
import ExportCard from "./ExportCard.jsx";
import { REPORT_OPTIONS } from "@/features/cohv-module/Report/report.service.js";
import { formatDateDMY } from "@/lib/dateFormat.js";

export default function ConsolidatedReportsTab({
  reportType,
  setReportType,
  fromDate,
  setFromDate,
  toDate,
  setToDate,
  searched,
  dateSummary,
  onSearch,
  onReset,
  onExportPdf,
  onExportExcel,
  working = false,
}) {
  const selected = REPORT_OPTIONS.find((o) => o.value === reportType) || REPORT_OPTIONS[0];
  const searchedLabel =
    searched &&
    (REPORT_OPTIONS.find((o) => o.value === searched.reportType)?.label || searched.reportType);

  return (
    <section className="rep-tab-panel" aria-label="Consolidated reports">
      <h2 className="rep-section-title">Consolidated reports</h2>

      {/* Report type selector */}
      <div className="rep-report-type">
        <label htmlFor="rep-type">Report type</label>
        <select
          id="rep-type"
          className="rep-date-input"
          value={reportType}
          disabled={working}
          onChange={(e) => setReportType(e.target.value)}
        >
          {REPORT_OPTIONS.map((o) => (
            <option key={o.value} value={o.value}>
              {o.label}
            </option>
          ))}
        </select>
        <span className="rep-report-type-hint">
          {selected.module
            ? "Each volunteer's details appear on top, then this module's records for the date range."
            : "The existing consolidated KPI summary."}
        </span>
      </div>

      {/* Date Filter Bar */}
      <div className="rep-filter-bar">
        <div className="rep-filter-inputs">
          <div className="rep-date-field">
            <label htmlFor="rep-from">From</label>
            <div className="rep-input-wrap">
              <input
                id="rep-from"
                type="date"
                value={fromDate}
                disabled={working}
                onChange={(e) => setFromDate(e.target.value)}
                className="rep-date-input"
              />
            </div>
          </div>

          <div className="rep-date-field">
            <label htmlFor="rep-to">To</label>
            <div className="rep-input-wrap">
              <input
                id="rep-to"
                type="date"
                value={toDate}
                disabled={working}
                onChange={(e) => setToDate(e.target.value)}
                className="rep-date-input"
              />
            </div>
          </div>

          <button type="button" className="rep-btn rep-btn-search" onClick={onSearch} disabled={working}>
            Search
          </button>

          <button type="button" className="rep-btn rep-btn-reset" onClick={onReset} disabled={working}>
            Reset
          </button>
        </div>

        <div className="rep-date-summary" role="status">
          {dateSummary}
        </div>
      </div>

      {/* Export cards appear only after a module is chosen and Search is clicked */}
      {searched ? (
        <>
          <p className="rep-export-ready">
            Showing <strong>{searchedLabel}</strong> for {formatDateDMY(searched.fromDate)} to {formatDateDMY(searched.toDate)}. Download below.
          </p>
          <div className="rep-exports-grid">
            <ExportCard type="pdf" title="Export PDF" onExport={onExportPdf} />
            <ExportCard type="excel" title="Export Excel" onExport={onExportExcel} />
          </div>
        </>
      ) : (
        <div className="rep-export-placeholder">
          Select a report type and a From/To date range, then click <strong>Search</strong> to generate the report.
        </div>
      )}
    </section>
  );
}
