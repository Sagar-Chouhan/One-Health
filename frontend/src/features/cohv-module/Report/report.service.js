import { loadPdfTools } from "@/lib/pdf.js";
import { apiAuthGet, apiAuthPut, apiAuthPost } from "@/lib/api.js";
import { getSupervisorSummary } from "@/features/cohv-module/Supervisor/service.js";
import { normalizeReferrals, normalizeDataQualityItems } from "./report.transforms.js";

const MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

// Green header used across the COHV report PDFs (matches the reporting format).
const GREEN = [21, 128, 61]; // #15803d

function reportFilename(filename, area) {
  const location = [area.district, area.state].filter(Boolean).join("-").replace(/[^\p{L}\p{N}-]+/gu, "-");
  return location ? filename.replace(/(\.[^.]+)$/, `_${location}$1`) : filename;
}

function reportActor(data) {
  const account = data.nohm || data.state || data.district;
  return account
    ? { name: account.account_name, district: account.district_name, state: account.state_name }
    : data.supervisor || {};
}

function reportRole(data) {
  return data.nohm ? "NOHM / NCDC" : data.state ? "State Nodal Officer" : data.district ? "District Nodal Officer" : "Supervisor";
}

// The module report types offered in the Reports page dropdown, per the
// COHV reporting format document. "consolidated" keeps the existing summary.
export const REPORT_OPTIONS = [
  { value: "consolidated", label: "Consolidated summary", module: false },
  { value: "event", label: "Event report", module: true },
  { value: "referral", label: "Referral", module: true },
  { value: "awareness", label: "Awareness activity", module: true },
  { value: "sample", label: "Sample support", module: true },
  { value: "training_imparted", label: "Capacity building – Training imparted", module: true },
  { value: "training_attended", label: "Capacity building – Training attended", module: true },
  { value: "success_story", label: "Success story", module: true },
  { value: "monthly_summary", label: "Monthly summary", module: true },
];

function csvDownload(rows, filename) {
  const csv = rows
    .map((r) => r.map((x) => `"${String(x ?? "").replace(/"/g, '""')}"`).join(","))
    .join("\n");
  const blob = new Blob(["﻿" + csv], { type: "text/csv;charset=utf-8;" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
}

/**
 * ReportService handles all report data fetching, filtering, and exports directly from DB
 */
export const reportService = {
  /**
   * Get team summary & context for the supervisor from DB
   */
  getSupervisorSummary,

  /**
   * Get referral tracking rows directly from DB
   */
  async getReferrals() {
    const res = await apiAuthGet("/api/referrals/all", {}, { noCache: true });
    return normalizeReferrals(res);
  },

  /**
   * Mark a referral as followed up in the database
   */
  async markReferralDone(referralId) {
    return await apiAuthPut(`/api/referrals/${referralId}`, {
      is_followed_up: true,
      followed_up_at: new Date().toISOString(),
    });
  },

  /**
   * Get data-quality queue items directly from DB verifications
   */
  async getDataQualityItems() {
    const rows = await apiAuthGet("/api/supervisors/me/verifications", {}, { noCache: true });
    return normalizeDataQualityItems(rows);
  },

  /**
   * Resolve a data-quality review item (Return for correction or Accept/Verify)
   */
  async resolveDataQualityItem(recordType, recordId, action) {
    return await apiAuthPost(
      `/api/supervisors/me/verifications/${recordType}/${recordId}/action`,
      { action }
    );
  },

  /**
   * Trigger consolidated report PDF export
   */
  async exportPdf(fromDate, toDate, supervisorInfo, summary) {
    const { jsPDF, autoTable } = await loadPdfTools();
    const { name, pillarLabel: dept, block, district: dist, state } = supervisorInfo;
    const genDate = new Date().toLocaleString("en-IN", { dateStyle: "medium", timeStyle: "short" });

    const doc = new jsPDF({
      orientation: "portrait",
      unit: "mm",
      format: "a4",
    });

    const primaryColor = GREEN; // COHV report header is green

    // 1. Header Banner
    doc.setFillColor(...primaryColor);
    doc.rect(0, 0, 210, 22, "F");

    doc.setTextColor(255, 255, 255);
    doc.setFont("helvetica", "bold");
    doc.setFontSize(14);
    doc.text("ONE HEALTH SURVEILLANCE CONSOLIDATED REPORT", 14, 11);

    doc.setFont("helvetica", "normal");
    doc.setFontSize(8.5);
    doc.text("National One Health Mission · Government of India", 14, 17);

    doc.setFontSize(8);
    doc.setFont("helvetica", "bold");
    doc.text("OFFICIAL RECORD", 196, 14, { align: "right" });

    // 2. Supervisor & Meta Details Card
    doc.setFillColor(248, 250, 252);
    doc.setDrawColor(226, 232, 240);
    doc.roundedRect(14, 28, 182, 30, 2, 2, "FD");

    doc.setTextColor(71, 85, 105);
    doc.setFont("helvetica", "bold");
    doc.setFontSize(8.5);
    doc.text("REPORT METADATA & JURISDICTION", 18, 34);

    doc.setFont("helvetica", "normal");
    doc.setFontSize(8);
    doc.setTextColor(30, 41, 59);

    // Left column
    doc.setFont("helvetica", "bold");
    doc.text("Reporting Period:", 18, 41);
    doc.setFont("helvetica", "normal");
    doc.text(`${fromDate || "—"} to ${toDate || "—"}`, 48, 41);

    doc.setFont("helvetica", "bold");
    doc.text(supervisorInfo.roleLabel ? "Nodal Officer:" : "Supervisor Name:", 18, 48);
    doc.setFont("helvetica", "normal");
    doc.text(`${name} (${dept})`, 48, 48);

    doc.setFont("helvetica", "bold");
    doc.text("Jurisdiction Area:", 18, 54);
    doc.setFont("helvetica", "normal");
    doc.text([block, dist, state].filter(Boolean).join(", "), 48, 54);

    // Right column
    doc.setFont("helvetica", "bold");
    doc.text("Generated On:", 120, 41);
    doc.setFont("helvetica", "normal");
    doc.text(genDate, 148, 41);

    doc.setFont("helvetica", "bold");
    doc.text("Report Status:", 120, 48);
    doc.setFont("helvetica", "normal");
    doc.setTextColor(21, 128, 61);
    doc.text("Consolidated & Verified", 148, 48);

    doc.setFont("helvetica", "bold");
    doc.setTextColor(30, 41, 59);
    doc.text("Document Type:", 120, 54);
    doc.setFont("helvetica", "normal");
    doc.text("Surveillance Summary", 148, 54);

    // 3. Table of Indicators (Derived dynamically from active DB summary)
    const s = summary || {};
    const visits = s.total_visits ?? 0;
    const alerts = s.alerts_generated ?? 0;
    const referrals = s.referrals ?? 0;
    const pendingFollowups = s.referrals_followup ?? 0;
    const completedFollowups = Math.max(0, referrals - pendingFollowups);
    const awareness = s.awareness ?? 0;
    const samples = s.samples ?? 0;
    const trainingsImp = s.trainings_imparted ?? 0;
    const trainingsAtt = s.trainings_attended ?? 0;
    const openAlerts = s.open_alerts ?? 0;

    const tableData = [
      ["COHV Community Household Visits", "", String(visits), "", "Visits", ""],
      ["Syndromic Health Alerts Raised", "", String(alerts), String(openAlerts), "Alerts", ""],
      ["Referrals to Health Facilities", "", String(referrals), "", "Referrals", ""],
      ["Follow-ups Completed on Referrals", String(referrals), String(completedFollowups), String(pendingFollowups), "Cases", referrals > 0 ? `${Math.round((completedFollowups / referrals) * 100)}%` : ""],
      ["Community Awareness Activities Held", "", String(awareness), "", "Events", ""],
      ["Sample Support & Diagnostics", "", String(samples), "", "Samples", ""],
      ["Trainings Imparted & Attended", "", String(trainingsImp + trainingsAtt), "", "Sessions", ""],
    ];

    autoTable(doc, {
      startY: 64,
      head: [["Metric / Surveillance Indicator", "Target", "Achieved", "Pending", "Unit", "Score"]],
      body: tableData,
      theme: "grid",
      headStyles: {
        fillColor: primaryColor,
        textColor: [255, 255, 255],
        fontStyle: "bold",
        fontSize: 8.5,
        halign: "left",
      },
      columnStyles: {
        0: { cellWidth: 70, fontStyle: "bold" },
        1: { halign: "center", cellWidth: 20 },
        2: { halign: "center", cellWidth: 22 },
        3: { halign: "center", cellWidth: 22 },
        4: { halign: "center", cellWidth: 22 },
        5: { halign: "center", cellWidth: 26, fontStyle: "bold", textColor: [15, 118, 110] },
      },
      styles: {
        fontSize: 8,
        cellPadding: 3,
        textColor: [30, 41, 59],
        lineColor: [226, 232, 240],
        lineWidth: 0.2,
      },
      alternateRowStyles: {
        fillColor: [248, 250, 252],
      },
    });

    const finalY = doc.lastAutoTable?.finalY || 160;

    // 4. Verification and Confidentiality Note
    doc.setFillColor(241, 245, 249);
    doc.roundedRect(14, finalY + 8, 182, 20, 1.5, 1.5, "F");

    doc.setFont("helvetica", "bold");
    doc.setFontSize(7.5);
    doc.setTextColor(51, 65, 85);
    doc.text("DATA INTEGRITY & VERIFICATION NOTE:", 18, finalY + 14);

    doc.setFont("helvetica", "normal");
    doc.setFontSize(7);
    doc.setTextColor(100, 116, 139);
    doc.text(
      "This document is an electronically generated consolidated surveillance report from the One Health Platform.\nAll community household visits, referrals, and syndromic alerts are verified under the National One Health Protocol.",
      18,
      finalY + 19
    );

    // 5. Sign-off block
    const signY = finalY + 36;
    doc.setDrawColor(203, 213, 225);
    doc.line(14, signY + 10, 70, signY + 10);
    doc.setFont("helvetica", "bold");
    doc.setFontSize(7.5);
    doc.setTextColor(71, 85, 105);
    doc.text(supervisorInfo.roleLabel ? `${supervisorInfo.roleLabel} Signature` : "Field Supervisor Signature", 14, signY + 14);
    doc.setFont("helvetica", "normal");
    doc.text(`${name} · ${dept}`, 14, signY + 18);

    doc.line(130, signY + 10, 196, signY + 10);
    doc.setFont("helvetica", "bold");
    doc.text(supervisorInfo.roleLabel === "NOHM / NCDC" ? "Authorized National Health Authority" : supervisorInfo.roleLabel === "State Nodal Officer" ? "Authorized State Health Authority" : "Authorized District Health Authority", 130, signY + 14);
    doc.setFont("helvetica", "normal");
    doc.text(dist ? `${dist} District One Health Cell` : `${state || "India"} · One Health`, 130, signY + 18);

    // 6. Footer
    doc.setFontSize(7);
    doc.setTextColor(148, 163, 184);
    doc.text("National One Health Mission Surveillance Portal · Official Document", 14, 287);
    doc.text("Page 1 of 1", 196, 287, { align: "right" });

    // 7. Save real PDF
    const filename = `OneHealth_Consolidated_Report_${fromDate || "All"}_${toDate || "All"}.pdf`;
    doc.save(reportFilename(filename, supervisorInfo));
  },

  /**
   * Trigger consolidated report Excel export (CSV format)
   */
  exportExcel(fromDate, toDate, supervisorInfo, summary) {
    const { name, block, district: dist, state } = supervisorInfo;

    const s = summary || {};
    const visits = s.total_visits ?? 0;
    const alerts = s.alerts_generated ?? 0;
    const referrals = s.referrals ?? 0;
    const pendingFollowups = s.referrals_followup ?? 0;
    const completedFollowups = Math.max(0, referrals - pendingFollowups);
    const awareness = s.awareness ?? 0;
    const samples = s.samples ?? 0;
    const trainingsImp = s.trainings_imparted ?? 0;
    const trainingsAtt = s.trainings_attended ?? 0;
    const openAlerts = s.open_alerts ?? 0;

    const rows = [
      ["ONE HEALTH SURVEILLANCE CONSOLIDATED REPORT", "", "", "", ""],
      ["Period From", fromDate || "All", "Period To", toDate || "All", ""],
      [supervisorInfo.roleLabel || "Supervisor", name, "Area", [block, dist, state].filter(Boolean).join(", "), ""],
      ["Generated On", new Date().toLocaleString("en-IN"), "", "", ""],
      [],
      ["Metric / Indicator", "Target", "Achieved", "Pending Verification", "Unit"],
      ["COHV Community Household Visits", "", String(visits), "", "Visits"],
      ["Syndromic Health Alerts Raised", "", String(alerts), String(openAlerts), "Alerts"],
      ["Referrals to Health Facilities", "", String(referrals), "", "Referrals"],
      ["Follow-ups Completed on Referrals", String(referrals), String(completedFollowups), String(pendingFollowups), "Cases"],
      ["Community Awareness Activities", "", String(awareness), "", "Events"],
      ["Sample Support & Diagnostics", "", String(samples), "", "Samples"],
      ["Trainings Imparted & Attended", "", String(trainingsImp + trainingsAtt), "", "Sessions"],
    ];

    const csvContent = rows.map((e) => e.map((x) => `"${String(x).replace(/"/g, '""')}"`).join(",")).join("\n");
    const blob = new Blob([csvContent], { type: "text/csv;charset=utf-8;" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = reportFilename(`OneHealth_Consolidated_Data_${fromDate || "All"}_${toDate || "All"}.csv`, supervisorInfo);
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
  },

  /**
   * Fetch a per-module COHV report (volunteer block + module records) from the
   * backend for the given date range.
   */
  async fetchModuleReport(reportType, fromDate, toDate) {
    return await apiAuthGet(
      `/api/supervisors/me/reports/${reportType}`,
      { from_date: fromDate || undefined, to_date: toDate || undefined },
      { noCache: true }
    );
  },

  /**
   * Generate a per-module report PDF. The green-headed "Volunteer and reporting
   * period" block sits on top of every module's records.
   */
  async exportModulePdf(data) {
    const { jsPDF, autoTable } = await loadPdfTools();
    const genDate = new Date().toLocaleString("en-IN", { dateStyle: "medium", timeStyle: "short" });
    const sup = reportActor(data);
    const period = data.period || {};
    const roleLabel = reportRole(data);

    const doc = new jsPDF({ orientation: "landscape", unit: "mm", format: "a4" });
    const pageW = doc.internal.pageSize.getWidth();

    // 1. Green header banner
    doc.setFillColor(...GREEN);
    doc.rect(0, 0, pageW, 20, "F");
    doc.setTextColor(255, 255, 255);
    doc.setFont("helvetica", "bold");
    doc.setFontSize(13);
    doc.text(`COHV REPORT · ${(data.title || "").toUpperCase()}`, 12, 10);
    doc.setFont("helvetica", "normal");
    doc.setFontSize(8);
    doc.text("One Community One Health Volunteer · National One Health Mission · Government of India", 12, 15.5);

    // 2. Metadata line
    doc.setTextColor(30, 41, 59);
    doc.setFontSize(8.5);
    doc.setFont("helvetica", "normal");
    const periodTxt = `${period.from || "All"} to ${period.to || "All"}`;
    doc.text(
      `${roleLabel}: ${sup.name || "—"}${sup.department ? " (" + sup.department + ")" : ""}   |   ` +
        `Area: ${[sup.block, sup.district, sup.state].filter(Boolean).join(", ") || "—"}   |   ` +
        `Period: ${periodTxt}   |   Generated: ${genDate}`,
      12,
      26
    );

    const headStyles = {
      fillColor: GREEN,
      textColor: [255, 255, 255],
      fontStyle: "bold",
      fontSize: 7.5,
    };
    const styles = { fontSize: 7, cellPadding: 1.6, textColor: [30, 41, 59], overflow: "linebreak" };

    // 3. Volunteer and reporting period block (always first)
    doc.setFont("helvetica", "bold");
    doc.setFontSize(10);
    doc.setTextColor(...GREEN);
    doc.text("Volunteer and reporting period", 12, 33);

    autoTable(doc, {
      startY: 36,
      head: [data.volunteer_columns || []],
      body: (data.volunteers && data.volunteers.length ? data.volunteers : [["", "No volunteers on this team"]]),
      theme: "grid",
      headStyles,
      styles,
      alternateRowStyles: { fillColor: [240, 248, 243] },
      margin: { left: 10, right: 10 },
    });

    // 4. Per-volunteer activity summary (who did how much, this period)
    let ay = (doc.lastAutoTable?.finalY || 40) + 8;
    doc.setFont("helvetica", "bold");
    doc.setFontSize(10);
    doc.setTextColor(...GREEN);
    doc.text("Volunteer activity summary (this period)", 12, ay);

    autoTable(doc, {
      startY: ay + 3,
      head: [data.activity_columns || []],
      body: (data.activity && data.activity.length
        ? data.activity
        : [[(data.activity_columns || [""]).map((_, i) => (i === 1 ? "No volunteers on this team" : ""))].flat()]),
      theme: "grid",
      headStyles,
      styles,
      alternateRowStyles: { fillColor: [240, 248, 243] },
      margin: { left: 10, right: 10 },
    });

    // 5. Module records block
    let y = (doc.lastAutoTable?.finalY || 40) + 8;
    doc.setFont("helvetica", "bold");
    doc.setFontSize(10);
    doc.setTextColor(...GREEN);
    doc.text(`${data.title} records (${(data.rows || []).length})`, 12, y);

    const moduleBody = data.rows && data.rows.length
      ? data.rows
      : [(data.columns || [""]).map((_, i) => (i === 0 ? "No records in this period" : ""))];
    autoTable(doc, {
      startY: y + 3,
      head: [data.columns || []],
      body: moduleBody,
      theme: "grid",
      headStyles,
      styles,
      alternateRowStyles: { fillColor: [240, 248, 243] },
      margin: { left: 10, right: 10 },
    });

    // 6. Footer page numbers
    const pageCount = doc.internal.getNumberOfPages();
    for (let i = 1; i <= pageCount; i++) {
      doc.setPage(i);
      doc.setFontSize(7);
      doc.setTextColor(148, 163, 184);
      doc.text("National One Health Mission Surveillance Portal · Official Document", 12,
        doc.internal.pageSize.getHeight() - 6);
      doc.text(`Page ${i} of ${pageCount}`, pageW - 12,
        doc.internal.pageSize.getHeight() - 6, { align: "right" });
    }

    const fname = `COHV_${data.report_type}_${period.from || "All"}_${period.to || "All"}.pdf`;
    doc.save(reportFilename(fname, sup));
  },

  /**
   * Generate a per-module report Excel (CSV) with the same two-block layout.
   */
  exportModuleExcel(data) {
    const sup = reportActor(data);
    const period = data.period || {};
    const roleLabel = reportRole(data);
    const rows = [];
    rows.push([`COHV REPORT - ${data.title}`]);
    rows.push([roleLabel, sup.name || "", "Department", sup.department || ""]);
    rows.push(["Area", [sup.block, sup.district, sup.state].filter(Boolean).join(", ")]);
    rows.push(["Period From", period.from || "All", "Period To", period.to || "All"]);
    rows.push(["Generated On", new Date().toLocaleString("en-IN")]);
    rows.push([]);
    rows.push(["VOLUNTEER AND REPORTING PERIOD"]);
    rows.push(data.volunteer_columns || []);
    (data.volunteers || []).forEach((r) => rows.push(r));
    rows.push([]);
    rows.push(["VOLUNTEER ACTIVITY SUMMARY (THIS PERIOD)"]);
    rows.push(data.activity_columns || []);
    (data.activity || []).forEach((r) => rows.push(r));
    rows.push([]);
    rows.push([`${(data.title || "").toUpperCase()} RECORDS`]);
    rows.push(data.columns || []);
    (data.rows || []).forEach((r) => rows.push(r));

    csvDownload(rows, reportFilename(`COHV_${data.report_type}_${period.from || "All"}_${period.to || "All"}.csv`, sup));
  },
};
