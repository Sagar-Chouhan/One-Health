import { useState, useEffect, useMemo, useCallback } from "react";
import { useSearchParams } from "react-router-dom";
import { useToast } from "@/shell/ToastContext.jsx";
import { getSupervisorProfile, normalizeSupervisorProfile } from "@/features/cohv-module/Supervisor/service.js";
import { api, getRequestArgs, useApiQuery } from "@/store/api.js";
import { useDispatch } from "react-redux";
import { normalizeReferrals, normalizeDataQualityItems } from "@/features/cohv-module/Report/report.transforms.js";
import { reportService } from "@/features/cohv-module/Report/report.service.js";

const VALID_TABS = ["consolidated", "referrals", "data-quality"];

function defaultDateRange() {
  const to = new Date();
  const from = new Date(to.getFullYear(), to.getMonth(), to.getDate() - 29);
  const fmt = (d) => [d.getFullYear(), d.getMonth() + 1, d.getDate()]
    .map((part) => String(part).padStart(2, "0")).join("-");
  return { from: fmt(from), to: fmt(to) };
}

function formatDateLabel(isoStr) {
  if (!isoStr) return "";
  const d = new Date(isoStr);
  const months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  return `${d.getDate()} ${months[d.getMonth()]} ${d.getFullYear()}`;
}

export function useReports() {
  const toast = useToast();
  const dispatch = useDispatch();
  const [searchParams, setSearchParams] = useSearchParams();

  const urlTab = searchParams.get("tab");
  const initialTab = urlTab && VALID_TABS.includes(urlTab) ? urlTab : "consolidated";

  const activeTab = initialTab;
  const [reportType, setReportType] = useState("consolidated");
  const [fromDate, setFromDate] = useState(() => defaultDateRange().from);
  const [toDate, setToDate] = useState(() => defaultDateRange().to);
  // Snapshot of what was last searched; export cards appear only after Search.
  const [searched, setSearched] = useState(null);
  const profileQuery = useApiQuery("/api/supervisors/me", {}, { auth: true });
  const summaryQuery = useApiQuery("/api/supervisors/me/summary", {}, { auth: true });
  const referralsQuery = useApiQuery("/api/referrals/all", {}, { auth: true });
  const qualityQuery = useApiQuery("/api/supervisors/me/verifications", {}, { auth: true });
  const session = useMemo(() => normalizeSupervisorProfile(profileQuery.data), [profileQuery.data]);
  const summary = summaryQuery.data;
  const referrals = useMemo(() => normalizeReferrals(referralsQuery.data), [referralsQuery.data]);
  const [resolvedIds, setResolvedIds] = useState([]);
  const dataQualityItems = useMemo(() => normalizeDataQualityItems(qualityQuery.data)
    .filter((item) => !resolvedIds.includes(item.id)), [qualityQuery.data, resolvedIds]);
  const loading = profileQuery.isLoading || summaryQuery.isLoading || referralsQuery.isLoading || qualityQuery.isLoading;
  const loadError = profileQuery.error || summaryQuery.error || referralsQuery.error || qualityQuery.error;
  useEffect(() => {
    if (loadError) toast(loadError.message || "Failed to load report data");
  }, [loadError, toast]);

  const setActiveTab = useCallback((tab) => {
    setSearchParams({ tab });
  }, [setSearchParams]);

  const { refetch: refetchProfile } = profileQuery;
  const { refetch: refetchSummary } = summaryQuery;
  const { refetch: refetchReferrals } = referralsQuery;
  const { refetch: refetchQuality } = qualityQuery;
  const loadData = useCallback(async () => {
    try {
      await Promise.all([
        refetchProfile().unwrap(), refetchSummary().unwrap(), refetchReferrals().unwrap(), refetchQuality().unwrap(),
      ]);
      return true;
    } catch (err) {
      toast(err.message || "Failed to load report data");
      return false;
    }
  }, [refetchProfile, refetchSummary, refetchReferrals, refetchQuality, toast]);

  // Compute formatted range summary e.g. "24 Sept 2026 – 24 Oct 2026 · 31 days"
  const dateSummary = useMemo(() => {
    if (!fromDate || !toDate) return "";
    const fromLabel = formatDateLabel(fromDate);
    const toLabel = formatDateLabel(toDate);
    const d1 = new Date(fromDate);
    const d2 = new Date(toDate);
    const diffTime = Math.abs(d2 - d1);
    const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24)) + 1;
    return `${fromLabel} – ${toLabel} · ${diffDays} days`;
  }, [fromDate, toDate]);

  // Changing the report type or dates invalidates a previous search, so the
  // export cards hide again until the user clicks Search with the new choice.
  const changeReportType = useCallback((v) => { setReportType(v); setSearched(null); }, []);
  const changeFromDate = useCallback((v) => { setFromDate(v); setSearched(null); }, []);
  const changeToDate = useCallback((v) => { setToDate(v); setSearched(null); }, []);

  // Actions
  const handleSearch = useCallback(async () => {
    if (!fromDate || !toDate) {
      toast("Please select both From and To dates.");
      return;
    }
    if (fromDate > toDate) {
      toast("From date cannot be after To date.");
      return;
    }
    if (!await loadData()) return;
    // Snapshot the exact choice the export will use.
    setSearched({ reportType, fromDate, toDate });
    toast(`Report ready for ${reportType} · ${fromDate} to ${toDate}. Use Export below.`);
  }, [reportType, fromDate, toDate, loadData, toast]);

  const handleReset = useCallback(() => {
    const { from, to } = defaultDateRange();
    setFromDate(from);
    setToDate(to);
    setReportType("consolidated");
    setSearched(null);
    loadData();
    toast("Filters reset to default 30-day period");
  }, [loadData, toast]);

  const handleMarkDone = useCallback(async (referral) => {
    const refId = typeof referral === "object" ? (referral.referral_id || referral.id) : referral;
    const refCode = typeof referral === "object" ? referral.referral_code : referral;
    try {
      await reportService.markReferralDone(refId);
      dispatch(api.util.updateQueryData("getRequest", getRequestArgs("/api/referrals/all", {}, true), (response) => {
        const row = response.data.find((r) => r.referral_id === refId || r.referral_code === refCode);
        if (row) row.is_followed_up = true;
      }));
      toast(`Referral ${refCode || refId} marked as followed up.`);
    } catch (err) {
      toast(err.message || "Could not update referral");
    }
  }, [dispatch, toast]);

  const handleReturnForCorrection = useCallback(async (id, eventCode) => {
    try {
      const parts = String(id).split("-");
      const recordType = parts[0];
      const recordId = parseInt(parts.slice(1).join("-"), 10);
      await reportService.resolveDataQualityItem(recordType, recordId, "RETURNED");
      setResolvedIds((previous) => [...previous, id]);
      toast(`Event ${eventCode || id} returned to volunteer for correction.`);
    } catch (err) {
      toast(err.message || "Action failed");
    }
  }, [toast]);

  const handleAcceptAnyway = useCallback(async (id, eventCode) => {
    try {
      const parts = String(id).split("-");
      const recordType = parts[0];
      const recordId = parseInt(parts.slice(1).join("-"), 10);
      await reportService.resolveDataQualityItem(recordType, recordId, "VERIFIED");
      setResolvedIds((previous) => [...previous, id]);
      toast(`Event ${eventCode || id} accepted and verified.`);
    } catch (err) {
      toast(err.message || "Action failed");
    }
  }, [toast]);

  const handleExportPdf = useCallback(async () => {
    if (!searched) {
      toast("Select a report type and date range, then click Search first.");
      return;
    }
    const { reportType: rt, fromDate: f, toDate: t } = searched;
    try {
      if (rt === "consolidated") {
        const [profile, counts] = await Promise.all([
          getSupervisorProfile(), reportService.getSupervisorSummary({ from_date: f, to_date: t }),
        ]);
        await reportService.exportPdf(f, t, profile, counts);
        toast("Consolidated PDF report downloaded successfully.");
        return;
      }
      const data = await reportService.fetchModuleReport(rt, f, t);
      await reportService.exportModulePdf(data);
      toast(`${data.title} PDF report downloaded successfully.`);
    } catch (err) {
      toast(err.message || "PDF export failed");
    }
  }, [searched, toast]);

  const handleExportExcel = useCallback(async () => {
    if (!searched) {
      toast("Select a report type and date range, then click Search first.");
      return;
    }
    const { reportType: rt, fromDate: f, toDate: t } = searched;
    try {
      if (rt === "consolidated") {
        const [profile, counts] = await Promise.all([
          getSupervisorProfile(), reportService.getSupervisorSummary({ from_date: f, to_date: t }),
        ]);
        reportService.exportExcel(f, t, profile, counts);
        toast("Consolidated Excel (CSV) report downloaded successfully.");
        return;
      }
      const data = await reportService.fetchModuleReport(rt, f, t);
      reportService.exportModuleExcel(data);
      toast(`${data.title} Excel (CSV) report downloaded successfully.`);
    } catch (err) {
      toast(err.message || "Excel export failed");
    }
  }, [searched, toast]);

  return {
    session,
    summary,
    activeTab,
    setActiveTab,
    reportType,
    setReportType: changeReportType,
    fromDate,
    setFromDate: changeFromDate,
    toDate,
    setToDate: changeToDate,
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
    loading,
  };
}
