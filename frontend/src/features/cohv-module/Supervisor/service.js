import { apiAuthGet, apiGet } from "../../../lib/api.js";
import { loadScript } from "../../../lib/loadScript.js";

// Metrics definitions matching One Health specifications
export const METRICS = [
  { k: "events", l: "Events", c: "#5B8BB8" },
  { k: "referrals", l: "Referrals", c: "#B85C78" },
  { k: "samples", l: "Sample support", c: "#7FA88C" },
  { k: "awareness", l: "Awareness", c: "#D18F6F" },
  { k: "imparted", l: "Trainings imparted", c: "#8B7EC4" },
  { k: "attended", l: "Trainings attended", c: "#E0B341" }
];

/**
 * Load the state and district boundaries used by the supervisor map.
 */
export async function ensureGlobalData() {
  if (typeof window === "undefined") return;

  const toLoad = [];
  if (!window.OH_DISTRICTS_GEO) toLoad.push(loadScript("/assets/js/districts-geo.js?v=2"));
  if (!window.OH_INDIA_GEO) toLoad.push(loadScript("/assets/js/india-geo.js?v=2"));

  if (toLoad.length > 0) {
    await Promise.allSettled(toLoad);
  }
}

/**
 * Get the currently active supervisor context and scope from database session
 */
export async function getSupervisorProfile() {
  const me = await apiAuthGet("/api/supervisors/me", {}, { noCache: true });
  return normalizeSupervisorProfile(me);
}

export function normalizeSupervisorProfile(me) {
  if (!me) return null;
  return {
    name: me.supervisor_name,
    title: me.designation || "",
    pillarLabel: me.department_name || me.cohv_type || "",
    district: me.district_name || "",
    block: me.block_name || "",
    state: me.state_name || "",
  };
}

/**
 * GET At a glance counts and status totals for the supervisor's team directly from DB
 */
export async function getSupervisorSummary(params = {}) {
  return apiAuthGet("/api/supervisors/me/summary", params, { noCache: true });
}

/**
 * GET volunteers assigned to this supervisor directly from database
 */
export async function getSupervisorVolunteers() {
  const team = await apiAuthGet("/api/supervisors/me/team", {}, { noCache: true });
  return normalizeSupervisorVolunteers(team);
}

export function normalizeSupervisorVolunteers(team = []) {
  return team.map((v) => ({
    ...v,
    id: v.volunteer_id,
    name: v.volunteer_name,
    village: v.village_name || "",
    district: v.district_name || "",
    state: v.state_name || "",
    designation: v.designation || "Community Volunteer",
    pillarLabel: v.department_name || "",
    latitude: v.reg_latitude,
    longitude: v.reg_longitude,
  }));
}

/**
 * GET Geo points and district boundary geometries
 */
export async function getSupervisorGeoData() {
  const [, aliases] = await Promise.all([
    ensureGlobalData(),
    apiGet("/api/master-geography-labels", {}, { noCache: true }).catch(() => null),
  ]);
  return {
    aliases,
    states: window.OH_INDIA_GEO?.features || [],
    districts: window.OH_DISTRICTS_GEO?.features || [],
  };
}

/**
 * Performance indicators list for KPI grid
 */
export function getPerformanceKPIs(summary) {
  const s = summary || {};
  return [
    { label: "Total visits", value: s.total_visits ?? 0, icon: "pin" },
    { label: "Alerts generated", value: s.alerts_generated ?? 0, icon: "alert" },
    { label: "Referrals", value: s.referrals ?? 0, icon: "share" },
    { label: "Pending follow-ups", value: s.referrals_followup ?? 0, icon: "clock" },
    { label: "Awareness activities", value: s.awareness ?? 0, icon: "megaphone" },
    { label: "Trainings imparted", value: s.trainings_imparted ?? 0, icon: "grad" },
    { label: "Trainings attended", value: s.trainings_attended ?? 0, icon: "book" },
    { label: "Success Stories", value: s.success_stories ?? 0, icon: "sync" }
  ];
}

/**
 * Download volunteer performance data as CSV
 */
export function exportVolunteersCSV(volunteers, activeMetrics, filename = "cohv-volunteer-performance.csv") {
  const metrics = activeMetrics || METRICS;
  const headers = ["Volunteer Name", "Designation", "Village", "District", "State", "Pillar", ...metrics.map((m) => m.l), "Total"];

  const rows = volunteers.map((v) => {
    const act = v.activity || {};
    const metricVals = metrics.map((m) => act[m.k] || 0);
    const total = metricVals.reduce((a, b) => a + b, 0);
    return [
      `"${(v.name || "").replace(/"/g, '""')}"`,
      `"${(v.designation || "").replace(/"/g, '""')}"`,
      `"${(v.village || "").replace(/"/g, '""')}"`,
      `"${(v.district || "").replace(/"/g, '""')}"`,
      `"${(v.state || "").replace(/"/g, '""')}"`,
      `"${(v.pillarLabel || "").replace(/"/g, '""')}"`,
      ...metricVals,
      total
    ].join(",");
  });

  const csvContent = "data:text/csv;charset=utf-8," + [headers.join(","), ...rows].join("\n");
  const encodedUri = encodeURI(csvContent);
  const link = document.createElement("a");
  link.setAttribute("href", encodedUri);
  link.setAttribute("download", filename);
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
}
