import React from "react";
import { ShellTop, ShellBottom } from "@/shell/Shell.jsx";
import { useReports } from "@/features/cohv-module/Report/hooks/useReports.js";
import SupervisorBanner from "@/features/cohv-module/Report/components/SupervisorBanner.jsx";
import ReportTabs from "@/features/cohv-module/Report/components/ReportTabs.jsx";
import ConsolidatedReportsTab from "@/features/cohv-module/Report/components/ConsolidatedReportsTab.jsx";
import ReferralsTab from "@/features/cohv-module/Report/components/ReferralsTab.jsx";
import DataQualityTab from "@/features/cohv-module/Report/components/DataQualityTab.jsx";
import "@/features/cohv-module/Report/report.css";

export default function ReportPage() {
  const {
    session,
    summary,
    activeTab,
    setActiveTab,
    reportType,
    setReportType,
    fromDate,
    setFromDate,
    toDate,
    setToDate,
    searched,
    dateSummary,
    handleSearch,
    handleReset,
    referrals,
    handleMarkDone,
    dataQualityItems,
    handleReturnForCorrection,
    handleAcceptAnyway,
    handleExportPdf,
    handleExportExcel,
  } = useReports();

  return (
    <>
      <ShellTop mode="supervisor" active="sup-reports" />

      <main id="main" className="rep-page">
        <SupervisorBanner session={session} summary={summary} />

        <div className="wrap">
          <ReportTabs activeTab={activeTab} onChange={setActiveTab} />

          {activeTab === "consolidated" && (
            <ConsolidatedReportsTab
              reportType={reportType}
              setReportType={setReportType}
              fromDate={fromDate}
              setFromDate={setFromDate}
              toDate={toDate}
              setToDate={setToDate}
              searched={searched}
              dateSummary={dateSummary}
              onSearch={handleSearch}
              onReset={handleReset}
              onExportPdf={handleExportPdf}
              onExportExcel={handleExportExcel}
            />
          )}

          {activeTab === "referrals" && (
            <ReferralsTab
              referrals={referrals}
              onMarkDone={handleMarkDone}
            />
          )}

          {activeTab === "data-quality" && (
            <DataQualityTab
              items={dataQualityItems}
              onReturnForCorrection={handleReturnForCorrection}
              onAcceptAnyway={handleAcceptAnyway}
            />
          )}
        </div>
      </main>

      <ShellBottom mode="supervisor" />
    </>
  );
}
