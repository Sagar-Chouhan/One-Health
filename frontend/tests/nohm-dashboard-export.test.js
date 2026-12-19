import test from "node:test";
import assert from "node:assert/strict";
import { buildDashboardExport, dashboardCsv, createDashboardPdf } from "../src/features/nohm-module/dashboardExport.js";

const snapshot = {
  account: { account_name: "National Officer", state_name: "North", district_name: "North District" },
  summary: { team_total: 250, supervisor_total: 1, total_visits: 31 },
  supervisors: [{ supervisor_code: "S1", supervisor_name: "Officer", state_name: "North", district_name: "North District", is_active: true, team_total: 250, activity: { events: 31 }, total_records: 31 }],
  volunteers: Array.from({ length: 250 }, (_, i) => ({ volunteer_code: `V${i + 1}`, volunteer_name: `Volunteer ${i + 1}`, state_name: "North", district_name: "North District", status: "ACTIVE", activity: { events: i } })),
};

test("dashboard export labels its selected area and includes the full loaded team", () => {
  const data = buildDashboardExport(snapshot);
  assert.equal(data.scope, "North District, North");
  assert.equal(data.sections[0].rows.find(([label]) => label === "Total volunteers")[1], 250);
  assert.equal(data.sections[1].rows.length, 1);
  assert.equal(data.sections[2].rows.length, 250);
  assert.equal(data.sections[2].rows[249][0], "V250");
  for (const section of data.sections) assert.ok(section.rows.every((row) => row.length === section.columns.length));
  assert.match(dashboardCsv(data), /V250/);
});

test("CSV preserves labels and quotes and treats spreadsheet formulas as text", () => {
  const data = buildDashboardExport({ ...snapshot, account: { account_name: '=HYPERLINK("example")', state_name: "All states / UTs" }, volunteers: [{ volunteer_code: "V1", volunteer_name: 'A, "B"', department_name: "  +formula", activity: {} }] });
  const csv = dashboardCsv(data);
  assert.equal(data.scope, "All states / UTs");
  assert.ok(csv.startsWith("\uFEFF"));
  assert.ok(csv.includes('"A, ""B"""'));
  assert.ok(csv.includes("'  +formula"));
  assert.ok(csv.includes("'=HYPERLINK"));
});

test("empty areas can export zero totals and empty detail tables", () => {
  const data = buildDashboardExport({ account: { account_name: "Officer", state_name: "Empty State" }, summary: { team_total: 0 } });
  assert.equal(data.sections[0].rows[0][1], 0);
  assert.deepEqual(data.sections[1].rows, []);
  assert.deepEqual(data.sections[2].rows, []);
  assert.match(dashboardCsv(data), /Empty State/);
});

test("PDF export renders all sections across pages with the selected area", () => {
  const pdf = createDashboardPdf(buildDashboardExport(snapshot));
  assert.ok(pdf.internal.getNumberOfPages() > 2);
  const output = pdf.output();
  assert.ok(output.startsWith("%PDF-"));
  assert.ok(output.includes("North District, North"));
  assert.ok(output.includes("V250"));
});
