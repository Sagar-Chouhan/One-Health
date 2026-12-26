import { useState } from "react";
import { useSearchParams } from "react-router-dom";
import { useApiQuery } from "@/store/api.js";
import { apiAuthGet } from "@/lib/api.js";
import DistrictPage from "@/features/district-module/components/DistrictPage.jsx";
import DistrictTable, { Status } from "@/features/district-module/components/DistrictTable.jsx";
import ReportTabs from "@/features/cohv-module/Report/components/ReportTabs.jsx";
import ConsolidatedReportsTab from "@/features/cohv-module/Report/components/ConsolidatedReportsTab.jsx";
import { reportService } from "@/features/cohv-module/Report/report.service.js";
import { formatDateCell, formatDateDMY } from "@/lib/dateFormat.js";
import "@/features/cohv-module/Report/report.css";
import { stateProfile, usePortal } from "@/features/state-module/api.js";

function initialDates() {
  const to = new Date();
  const from = new Date(to.getFullYear(), to.getMonth(), to.getDate() - 29);
  const format = (date) => [date.getFullYear(), String(date.getMonth() + 1).padStart(2, "0"), String(date.getDate()).padStart(2, "0")].join("-");
  return { from: format(from), to: format(to) };
}

export default function StateReports() {
  const { account, mode, prefix, apiBase, scope, area } = usePortal();
  const [params, setParams] = useSearchParams();
  const activeTab = ["referrals", "data-quality"].includes(params.get("tab")) ? params.get("tab") : "consolidated";
  const [dates, setDates] = useState(initialDates);
  const [type, setType] = useState("consolidated");
  const [searched, setSearched] = useState(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const page = Math.max(1, Number(params.get("page")) || 1);
  const referrals = useApiQuery(`${apiBase}/reports/referral`, scope, { auth: true, skip: activeTab !== "referrals" });
  const quality = useApiQuery(`${apiBase}/verifications`, { ...scope, page, page_size: 25 }, { auth: true, skip: activeTab !== "data-quality" });
  const change = (setValue, value) => { setValue(value); setSearched(null); setError(""); };
  const search = async () => {
    if (busy) return;
    if (!dates.from || !dates.to || dates.from > dates.to) { setError("Select a valid From and To date range."); return; }
    setBusy(true); setError(""); setSearched(null);
    try {
      const data = await apiAuthGet(type === "consolidated" ? `${apiBase}/summary` : `${apiBase}/reports/${type}`,
        { ...scope, from_date: dates.from, to_date: dates.to }, { noCache: true });
      setSearched({ reportType: type, fromDate: dates.from, toDate: dates.to, data });
    } catch (reason) { setError(reason.message || "Unable to prepare report."); }
    finally { setBusy(false); }
  };
  const exportReport = async (format) => {
    if (!searched || busy) return;
    setBusy(true); setError("");
    try {
      if (searched.reportType === "consolidated") {
        await reportService[format === "pdf" ? "exportPdf" : "exportExcel"](searched.fromDate, searched.toDate, stateProfile(account), searched.data);
      } else await reportService[format === "pdf" ? "exportModulePdf" : "exportModuleExcel"](searched.data);
    } catch (reason) { setError(reason.message || "Report export failed."); }
    finally { setBusy(false); }
  };
  const referralRows = (referrals.data?.rows || []).map((row, index) => ({ id: index, values: row }));
  const qualityColumns = [
    { key: "record_code", label: "Record ID" }, { key: "volunteer_name", label: "Volunteer" }, { key: "district_name", label: "District" },
    { key: "record_type", label: "Record type", render: (row) => row.record_type.replaceAll("_", " ") },
    { key: "record_date", label: "Date", render: (row) => formatDateDMY(row.record_date) }, { key: "verification_status", label: "Review status", render: (row) => <Status value={row.verification_status} /> },
  ];
  const setPage = (value) => setParams({ tab: activeTab, page: String(value) });
  if (mode === "nohm") qualityColumns.splice(2, 0, { key: "state_name", label: "State / UT" });
  return <DistrictPage mode={mode} title="Reports" active={`${prefix}-reports`}>
    <ReportTabs activeTab={activeTab} onChange={(tab) => setParams({ tab })} />
    {error && <p className="district-error" role="alert">{error}</p>}
    {busy && <p className="district-report-notice" role="status">Preparing report…</p>}
    {activeTab === "consolidated" && <ConsolidatedReportsTab working={busy} reportType={type} setReportType={(value) => change(setType, value)}
      fromDate={dates.from} toDate={dates.to} setFromDate={(value) => change(setDates, { ...dates, from: value })} setToDate={(value) => change(setDates, { ...dates, to: value })}
      searched={searched} dateSummary={`${formatDateDMY(dates.from)} to ${formatDateDMY(dates.to)} · ${mode === "nohm" ? area : account.state_name}`} onSearch={search}
      onReset={() => { setDates(initialDates()); setType("consolidated"); setSearched(null); setError(""); }}
      onExportPdf={() => exportReport("pdf")} onExportExcel={() => exportReport("csv")} />}
    {activeTab === "referrals" && <><p className="district-report-notice">Referral records and follow-up status across {area}.</p>
      <DistrictTable columns={(referrals.data?.columns || []).map((label, index) => ({ key: String(index), label, render: (row) => formatDateCell(row.values[index]) || "—" }))}
        rows={referralRows.slice((page - 1) * 25, page * 25)} rowKey={(row) => row.id} loading={referrals.isFetching} error={referrals.error} onRetry={referrals.refetch}
        page={page} total={referralRows.length} onPage={setPage} /></>}
    {activeTab === "data-quality" && <><p className="district-report-notice">Verification status of records submitted by volunteers across {area}.</p>
      <DistrictTable columns={qualityColumns} rows={quality.currentData?.data || []} rowKey={(row) => `${row.record_type}-${row.record_id}`}
        loading={quality.isFetching} error={quality.error} onRetry={quality.refetch} page={page} total={quality.currentData?.total || 0} onPage={setPage} /></>}
  </DistrictPage>;
}
