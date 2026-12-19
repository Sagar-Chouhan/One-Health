import React from "react";
import AttachmentViewer from "./AttachmentViewer.jsx";
import { useApiQuery } from "../../store/api.js";

// Keys we never show as a generic field (internal, shown elsewhere, or replaced
// by a resolved *_name field). Any key ending in `_id` is also hidden unless
// whitelisted below, because those are foreign-key ids resolved to names.
const HIDDEN_KEYS = new Set([
  "record_type", "record_id", "record_code", "volunteer_id", "village_lgd_code",
  "gram_panchayat_lgd_code", "block_lgd_code", "district_lgd_code", "state_lgd_code",
  "client_ref", "device_id", "created_at", "updated_at", "verification_status",
  "captured_at", "latitude", "longitude", "gps_accuracy_m", "attachments",
  "photos", "videos", "documents", "volunteer_name", "volunteer_code",
  "event_report_code", "referral_code", "awareness_code", "sample_code",
]);
const ID_WHITELIST = new Set(["linked_event_code"]);

// Nicer labels for known columns; anything else is prettified from snake_case.
const LABELS = {
  event_type: "Event type",
  event_type_other: "Event type (other)",
  population_type: "Population type",
  population_other: "Population (other)",
  population_subcategory: "Population subcategory",
  sector_code: "Sector",
  event_date: "Event date",
  event_time: "Event time",
  purpose_of_visit: "Purpose of visit",
  location_type: "Location type",
  total_visits: "Total visits",
  is_out_of_area: "Out of area",
  description: "Description",
  observations: "Observations",
  action_taken: "Action taken",
  referral_generated: "Referral generated",
  alert_generated: "Alert generated",
  follow_up_required: "Follow-up required",
  gps_unavailable_reason: "GPS unavailable reason",
  referral_stream: "Referral stream",
  referral_facility: "Referral facility",
  referral_date: "Referral date",
  reason: "Reason for referral",
  is_followed_up: "Followed up",
  followed_up_at: "Followed up at",
  linked_event_code: "Linked event",
  awareness_activity: "Activity",
  activity_date: "Activity date",
  people_reached: "People reached",
  awareness_topics: "Topics covered",
  topic_other: "Topic (other)",
  departments: "Departments involved",
  department_other: "Department (other)",
  sample_type: "Sample type",
  sample_date: "Sample date",
  sample_count: "Sample count",
  village_name: "Village / Ward",
  gram_panchayat_name: "Gram Panchayat",
  block_name: "Block / Mandal",
  district_name: "District",
  division_name: "Division",
};

// Field display order (known keys first, in this order; rest appended).
const ORDER = [
  "event_type", "event_type_other", "sector_code", "event_date", "event_time",
  "purpose_of_visit", "location_type", "total_visits", "population_type",
  "population_subcategory", "population_other", "is_out_of_area",
  "awareness_activity", "activity_date", "people_reached", "awareness_topics",
  "topic_other", "departments", "department_other",
  "sample_type", "sample_date", "sample_count",
  "referral_stream", "referral_facility", "referral_date", "reason",
  "linked_event_code", "is_followed_up", "followed_up_at",
  "description", "observations", "action_taken",
  "referral_generated", "alert_generated", "follow_up_required",
  "village_name", "gram_panchayat_name", "block_name", "district_name", "division_name",
  "gps_unavailable_reason",
];

const prettify = (k) =>
  LABELS[k] ||
  k.replace(/_/g, " ").replace(/\b\w/g, (c) => c.toUpperCase());

const isBlank = (v) =>
  v === null || v === undefined || v === "" ||
  (Array.isArray(v) && v.length === 0);

const looksLikeDate = (v) =>
  typeof v === "string" && /^\d{4}-\d{2}-\d{2}/.test(v);

function formatValue(v) {
  if (isBlank(v)) return "—";
  if (typeof v === "boolean") return v ? "Yes" : "No";
  if (Array.isArray(v)) return v.join(", ");
  if (looksLikeDate(v)) return String(v).split("T")[0];
  return String(v);
}

// Long free-text fields rendered full-width as paragraphs.
const LONG_FIELDS = new Set(["description", "observations", "action_taken", "reason"]);

export default function RecordDetailsModal({ record, onClose }) {
  const query = useApiQuery(`/api/supervisors/me/verifications/${record?.record_type}/${record?.record_id}`, {}, {
    auth: true, skip: !record?.record_type || !record?.record_id,
  });
  const detail = query.currentData;
  const loading = query.isFetching;
  const error = query.error?.message;

  if (!record) return null;

  const src = detail || record;
  const code = src.record_code || record.record_code || `ID-${record.record_id}`;
  const type = record.type_label || src.record_type || "Record Details";
  const volunteer = src.volunteer_name || record.volunteer_name || "—";
  const village = src.village_name || record.village_name || "—";
  const date =
    src.event_date || src.activity_date || src.sample_date || src.referral_date ||
    record.captured_at || src.captured_at || record.created_at || "—";
  const status = src.verification_status || record.verification_status || "—";
  const attachments = (detail && detail.attachments) || record.attachments || [];

  // GPS line, if coordinates present
  const gps =
    src.latitude != null && src.longitude != null
      ? `${Number(src.latitude).toFixed(5)}, ${Number(src.longitude).toFixed(5)}` +
        (src.gps_accuracy_m != null ? ` (±${src.gps_accuracy_m} m)` : "")
      : null;

  // Build the ordered field list from the resolved detail.
  let fields = [];
  if (detail) {
    const keys = Object.keys(detail).filter((k) => {
      if (HIDDEN_KEYS.has(k)) return false;
      if (k.endsWith("_id") && !ID_WHITELIST.has(k)) return false;
      return !isBlank(detail[k]);
    });
    const ordered = [
      ...ORDER.filter((k) => keys.includes(k)),
      ...keys.filter((k) => !ORDER.includes(k)).sort(),
    ];
    fields = ordered.map((k) => ({ key: k, label: prettify(k), value: formatValue(detail[k]), long: LONG_FIELDS.has(k) }));
  }

  return (
    <div
      className="fixed inset-0 bg-slate-950/65 backdrop-blur-xs z-50 flex items-center justify-center p-4 animate-fadeIn"
      onClick={onClose}
    >
      <div
        className="bg-white rounded-2xl w-full max-w-2xl max-h-[90vh] overflow-y-auto shadow-2xl flex flex-col"
        onClick={(e) => e.stopPropagation()}
      >
        {/* Header */}
        <div className="p-4.5 md:p-6 border-b border-slate-200 flex items-center justify-between bg-slate-50/50 sticky top-0">
          <div>
            <div className="flex items-center gap-2">
              <span className="font-mono text-xs font-bold text-slate-500 tracking-wider">{code}</span>
              <span className="px-2 py-0.5 rounded-full text-[10px] font-extrabold uppercase bg-teal-100 text-teal-800">
                {type}
              </span>
            </div>
            <h3 className="text-base md:text-lg font-extrabold text-slate-900 m-0 mt-1">
              Record details
            </h3>
          </div>
          <button
            type="button"
            className="text-slate-400 hover:text-slate-900 text-2xl leading-none cursor-pointer p-1"
            onClick={onClose}
            aria-label="Close"
          >
            ×
          </button>
        </div>

        {/* Content Body */}
        <div className="p-4.5 md:p-6 flex flex-col gap-4">
          {/* Metadata Grid */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-2.5 p-3 rounded-xl bg-slate-50 border border-slate-200 text-xs">
            <div>
              <span className="text-[10px] uppercase font-bold text-slate-500 block">Volunteer</span>
              <span className="font-semibold text-slate-900">{volunteer}</span>
              {src.volunteer_code && (
                <span className="font-mono text-[10px] text-slate-500 block">{src.volunteer_code}</span>
              )}
            </div>
            <div>
              <span className="text-[10px] uppercase font-bold text-slate-500 block">Village / Loc</span>
              <span className="font-semibold text-slate-900">{village}</span>
            </div>
            <div>
              <span className="text-[10px] uppercase font-bold text-slate-500 block">Date</span>
              <span className="font-semibold text-slate-900">{String(date).split("T")[0]}</span>
            </div>
            <div>
              <span className="text-[10px] uppercase font-bold text-slate-500 block">Status</span>
              <span className="font-bold text-slate-800">{status}</span>
            </div>
          </div>

          {/* Full volunteer-entered detail */}
          <div className="flex flex-col gap-2">
            <span className="text-xs font-bold text-slate-700 uppercase tracking-wide">
              Submitted details
            </span>

            {loading && (
              <div className="flex items-center gap-2 text-sm text-slate-500 py-4">
                <span className="w-4 h-4 rounded-full border-2 border-slate-300 border-t-slate-600 animate-spin" />
                Loading full details…
              </div>
            )}

            {error && !loading && (
              <div className="text-xs text-red-700 bg-red-50 border border-red-200 rounded-lg p-3">
                {error}
              </div>
            )}

            {!loading && !error && detail && (
              fields.length ? (
                <div className="grid grid-cols-1 md:grid-cols-2 gap-x-4 gap-y-0 rounded-xl border border-slate-200 overflow-hidden">
                  {fields.map((f) => (
                    <div
                      key={f.key}
                      className={`px-3 py-2 border-b border-slate-100 ${f.long ? "md:col-span-2" : ""}`}
                    >
                      <span className="text-[10px] uppercase font-bold text-slate-500 block">{f.label}</span>
                      <span className={`text-sm text-slate-800 ${f.long ? "whitespace-pre-wrap leading-relaxed" : "font-medium"}`}>
                        {f.value}
                      </span>
                    </div>
                  ))}
                  {gps && (
                    <div className="px-3 py-2 border-b border-slate-100 md:col-span-2">
                      <span className="text-[10px] uppercase font-bold text-slate-500 block">GPS location</span>
                      <span className="text-sm text-slate-800 font-mono">{gps}</span>
                    </div>
                  )}
                </div>
              ) : (
                <p className="text-xs text-slate-500 italic m-0">No additional fields recorded.</p>
              )
            )}
          </div>

          {/* Attachments Section */}
          <div className="flex flex-col gap-2 pt-2 border-t border-slate-200">
            <AttachmentViewer attachments={attachments} title="Record Attachments" requireTeamAccess />
          </div>
        </div>

        {/* Footer */}
        <div className="p-4 border-t border-slate-200 flex justify-end bg-slate-50 rounded-b-2xl">
          <button
            type="button"
            className="px-4.5 py-2 rounded-lg border border-slate-300 text-xs font-bold text-slate-700 bg-white hover:bg-slate-50 cursor-pointer"
            onClick={onClose}
          >
            Close
          </button>
        </div>
      </div>
    </div>
  );
}
