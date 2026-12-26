import { loadPdfTools } from "@/lib/pdf.js";

const METRICS = [
  ["events", "Events"], ["referrals", "Referrals"], ["samples", "Samples"],
  ["awareness", "Awareness"], ["imparted", "Trainings imparted"], ["attended", "Trainings attended"],
];
const SUMMARY_FIELDS = [
  ["team_total", "Total volunteers"], ["active_count", "Active volunteers"],
  ["pending_approvals", "Pending COHV approvals"], ["inactive_count", "Inactive volunteers"],
  ["suspended_count", "Suspended volunteers"], ["rejected_count", "Rejected volunteers"],
  ["supervisor_total", "Supervisors"], ["active_supervisors", "Active supervisors"],
  ["inactive_supervisors", "Inactive supervisors"], ["unassigned_volunteers", "Unassigned volunteers"],
  ["awaiting_verification", "Awaiting verification"], ["total_visits", "Total visits"],
  ["alerts_generated", "Alerts generated"], ["open_alerts", "Open alerts"],
  ["referrals", "Referrals"], ["referrals_followup", "Referrals to follow up"],
  ["samples", "Samples"], ["awareness", "Awareness activities"],
  ["trainings_imparted", "Trainings imparted"], ["trainings_attended", "Trainings attended"],
  ["meetings", "Meetings"], ["success_stories", "Success stories"],
];

export function buildDashboardExport({ account, summary, supervisors = [], volunteers = [] }) {
  const scope = [account.district_name, account.state_name].filter(Boolean).join(", ") || "All states / UTs";
  const metrics = (row) => METRICS.map(([key]) => Number(row.activity?.[key]) || 0);
  return {
    scope, account: account.account_name, generated: new Date().toLocaleString("en-IN"),
    filename: `NOHM_Dashboard_${scope.replace(/[^\p{L}\p{N}-]+/gu, "-")}_${new Date().toISOString().slice(0, 10)}`,
    sections: [
      { title: "Dashboard summary", columns: ["Indicator", "Count"], rows: SUMMARY_FIELDS.map(([key, label]) => [label, summary[key] ?? 0]) },
      { title: "Supervisor performance", columns: ["Supervisor ID", "Name", "State / UT", "District", "Department", "Status", "Volunteers", ...METRICS.map(([, label]) => label), "Total records"],
        rows: supervisors.map((row) => [row.supervisor_code, row.supervisor_name, row.state_name, row.district_name, row.department_name,
          row.is_active ? "Active" : "Inactive", row.team_total || 0, ...metrics(row), row.total_records || 0]) },
      { title: "Volunteer activity", columns: ["COHV ID", "Name", "State / UT", "District", "Block", "Village", "Department", "Supervisor", "Status", ...METRICS.map(([, label]) => label)],
        rows: volunteers.map((row) => [row.volunteer_code, row.volunteer_name, row.state_name, row.district_name, row.block_name, row.village_name,
          row.department_name, row.supervisor_name || "Unassigned", row.status, ...metrics(row)]) },
    ],
  };
}

function csvCell(value) {
  let text = String(value ?? "");
  if (typeof value === "string" && (/^\s*[=+\-@]/.test(text) || /^[\t\r\n]/.test(text))) text = "'" + text;
  return `"${text.replaceAll('"', '""')}"`;
}

export function dashboardCsv(data) {
  const rows = [["NOHM / NCDC Dashboard"], ["Area", data.scope], ["Account", data.account], ["Generated", data.generated]];
  for (const section of data.sections) rows.push([], [section.title], section.columns, ...section.rows);
  return "\uFEFF" + rows.map((row) => row.map(csvCell).join(",")).join("\r\n");
}

export function exportDashboardCsv(data) {
  const blob = new Blob([dashboardCsv(data)], { type: "text/csv;charset=utf-8;" });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = `${data.filename}.csv`;
  document.body.appendChild(link);
  link.click();
  link.remove();
  window.setTimeout(() => URL.revokeObjectURL(url), 1000);
}

export async function createDashboardPdf(data) {
  const { jsPDF, autoTable } = await loadPdfTools();
  const doc = new jsPDF({ orientation: "landscape", unit: "mm", format: "a4" });
  doc.setFontSize(16);
  doc.setTextColor(128, 43, 72);
  doc.text("NOHM / NCDC Dashboard", 12, 16);
  doc.setFontSize(9);
  doc.setTextColor(51, 65, 85);
  const metadata = doc.splitTextToSize(`Area: ${data.scope}\nAccount: ${data.account}\nGenerated: ${data.generated}`, 270);
  doc.text(metadata, 12, 24);
  let y = 27 + metadata.length * 4;
  for (const section of data.sections) {
    if (y > doc.internal.pageSize.getHeight() - 35) { doc.addPage(); y = 16; }
    doc.setFontSize(11);
    doc.text(section.title, 12, y);
    autoTable(doc, {
      startY: y + 4, head: [section.columns],
      body: section.rows.length ? section.rows.map((row) => row.map((value) => value ?? "")) : [["No records for this area"]],
      theme: "grid", styles: { fontSize: 7, cellPadding: 1.5 },
      headStyles: { fillColor: [128, 43, 72] }, margin: { top: 14, bottom: 16, left: 12, right: 12 },
    });
    y = doc.lastAutoTable.finalY + 12;
  }
  const pages = doc.internal.getNumberOfPages();
  for (let page = 1; page <= pages; page++) {
    doc.setPage(page);
    doc.setFontSize(7);
    doc.setTextColor(100, 116, 139);
    doc.text(`NOHM / NCDC | Page ${page} of ${pages}`, 12, doc.internal.pageSize.getHeight() - 6);
  }
  return doc;
}

export async function exportDashboardPdf(data) {
  const doc = await createDashboardPdf(data);
  doc.save(`${data.filename}.pdf`);
}
