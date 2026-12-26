import React, { useEffect } from "react";
import AttachmentViewer from "./AttachmentViewer.jsx";
import { useApiQuery } from "../../store/api.js";
import { formatDateCell, formatDateDMY } from "../../lib/dateFormat.js";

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
  "training_attended_code", "training_imparted_code", "story_code",
  "meeting_code", "coverage_code",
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
  training_name: "Training",
  training_date: "Training date",
  venue: "Venue",
  chaired_by: "Chaired by",
  key_points: "Key points",
  certificate_issued: "Certificate issued",
  organised_by: "Organised by",
  duration: "Duration",
  remarks: "Remarks",
  title: "Story title",
  story_date: "Story date",
  location_text: "Location",
  one_health_issue: "One Health issue",
  situation: "Situation",
  outcome: "Outcome",
  community_benefit: "Community benefit",
  lessons_learned: "Lessons learned",
  is_innovation: "Best practice / Innovation",
  meeting_date: "Meeting date",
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
  "training_name", "training_date", "venue", "chaired_by", "organised_by",
  "duration", "certificate_issued", "key_points", "remarks",
  "title", "story_date", "one_health_issue", "location_text", "is_innovation",
  "situation", "outcome", "community_benefit", "lessons_learned",
  "meeting_date",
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
  if (looksLikeDate(v)) return formatDateDMY(v);
  return String(v);
}

// Long free-text fields rendered full-width as paragraphs.
const LONG_FIELDS = new Set([
  "description", "observations", "action_taken", "reason",
  "key_points", "remarks", "situation", "outcome",
  "community_benefit", "lessons_learned",
]);

export default function RecordDetailsModal({ record, onClose }) {
  const query = useApiQuery(`/api/supervisors/me/verifications/${record?.record_type}/${record?.record_id}`, {}, {
    auth: true, skip: !record?.record_type || !record?.record_id,
  });
  const historyQuery = useApiQuery(`/api/supervisors/me/verifications/${record?.record_type}/${record?.record_id}/history`, {}, {
    auth: true, skip: !record?.record_type || !record?.record_id, refetchOnMountOrArgChange: true,
  });
  const detail = query.currentData;
  const history = historyQuery.currentData || [];
  const loading = query.isFetching;
  const error = query.error?.message;

  useEffect(() => {
    if (!record) return;
    const prevOverflow = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    const onKeyDown = (event) => {
      if (event.key === "Escape") onClose?.();
    };
    window.addEventListener("keydown", onKeyDown);
    return () => {
      document.body.style.overflow = prevOverflow;
      window.removeEventListener("keydown", onKeyDown);
    };
  }, [record, onClose]);

  if (!record) return null;

  const src = detail || record;
  const code = src.record_code || record.record_code || `ID-${record.record_id}`;
  const type = record.type_label || src.record_type || "Record Details";
  const volunteer = src.volunteer_name || record.volunteer_name || "—";
  const village = src.village_name || record.village_name || src.location_text || src.venue || "—";
  const date =
    src.event_date || src.activity_date || src.sample_date || src.referral_date ||
    src.training_date || src.story_date || src.meeting_date ||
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

  const statusLabel = String(status || "—").replace(/_/g, " ");
  const statusBadgeClass =
    status === "VERIFIED" || status === "CLOSED"
      ? "bg-emerald-50 text-emerald-700 border-emerald-200"
      : status === "RETURNED" || status === "REJECTED"
        ? "bg-red-50 text-red-700 border-red-200"
        : status === "ESCALATED"
          ? "bg-amber-50 text-amber-800 border-amber-200"
          : "bg-violet-50 text-violet-700 border-violet-200";

  return (
    <div
      className="fixed inset-0 z-50 bg-slate-950/60 backdrop-blur-sm flex items-center justify-center p-4 sm:p-6"
      onClick={onClose}
      role="dialog"
      aria-modal="true"
      aria-label="Record details"
    >
      <div
        className="bg-white rounded-2xl w-full max-w-2xl max-h-[85vh] overflow-hidden shadow-2xl border border-slate-200 flex flex-col"
        onClick={(e) => e.stopPropagation()}
      >
        {/* Fixed Header */}
        <div className="shrink-0 px-6 py-4 bg-white border-b border-slate-200 flex items-start justify-between gap-4">
          <div className="min-w-0">
            <div className="flex flex-wrap items-center gap-2">
              <span className="font-mono text-xs font-bold text-slate-600 tracking-wider">{code}</span>
              <span className="px-2 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wide bg-teal-50 text-teal-700 border border-teal-200">
                {type}
              </span>
              {status && status !== "—" && (
                <span className={`px-2 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wide border ${statusBadgeClass}`}>
                  {statusLabel}
                </span>
              )}
            </div>
            <h3 className="text-lg font-extrabold text-slate-900 m-0 mt-1.5 leading-tight">
              Record details
            </h3>
          </div>
          <button
            type="button"
            className="shrink-0 w-8 h-8 rounded-lg flex items-center justify-center text-slate-400 hover:text-slate-700 hover:bg-slate-100 text-xl leading-none cursor-pointer transition-colors"
            onClick={onClose}
            aria-label="Close"
          >
            ×
          </button>
        </div>

        {/* Scrollable Body */}
        <div className="flex-1 overflow-y-auto px-6 py-5 space-y-5">
          {/* Metadata Grid */}
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-4 p-4 rounded-xl bg-slate-50 border border-slate-200 text-xs">
            <div className="min-w-0">
              <span className="text-[10px] uppercase font-bold tracking-wider text-slate-500 block mb-1">Volunteer</span>
              <span className="font-semibold text-slate-900 block truncate" title={volunteer}>{volunteer}</span>
              {src.volunteer_code && (
                <span className="font-mono text-[10px] text-slate-500 block mt-0.5">{src.volunteer_code}</span>
              )}
            </div>
            <div className="min-w-0">
              <span className="text-[10px] uppercase font-bold tracking-wider text-slate-500 block mb-1">Village / Loc</span>
              <span className="font-semibold text-slate-900 block truncate" title={village}>{village}</span>
            </div>
            <div className="min-w-0">
              <span className="text-[10px] uppercase font-bold tracking-wider text-slate-500 block mb-1">Date</span>
              <span className="font-semibold text-slate-900 block">{formatDateDMY(date)}</span>
            </div>
            <div className="min-w-0">
              <span className="text-[10px] uppercase font-bold tracking-wider text-slate-500 block mb-1">Status</span>
              <span className="font-semibold text-slate-900 block">{statusLabel}</span>
            </div>
          </div>

          {/* Full volunteer-entered detail */}
          <div className="space-y-2.5">
            <span className="text-[11px] font-bold text-slate-600 uppercase tracking-wider block">
              Submitted details
            </span>

            {loading && (
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 p-4 rounded-xl border border-slate-200" aria-busy="true">
                {Array.from({ length: 6 }).map((_, idx) => (
                  <div key={idx} className="space-y-2 animate-pulse">
                    <div className="h-2.5 w-20 bg-slate-200 rounded" />
                    <div className="h-4 w-3/4 bg-slate-100 rounded" />
                  </div>
                ))}
              </div>
            )}

            {error && !loading && (
              <div className="text-xs font-medium text-red-700 bg-red-50 border border-red-200 rounded-xl p-3.5" role="alert">
                {error}
              </div>
            )}

            {!loading && !error && detail && (
              fields.length ? (
                <div className="grid grid-cols-1 sm:grid-cols-2 rounded-xl border border-slate-200 bg-white overflow-hidden">
                  {fields.map((f) => (
                    <div
                      key={f.key}
                      className={`px-4 py-3 border-b border-slate-100 ${f.long ? "sm:col-span-2 bg-slate-50/40" : ""}`}
                    >
                      <span className="text-[10px] uppercase font-bold tracking-wider text-slate-500 block mb-1">{f.label}</span>
                      <span className={`text-sm text-slate-800 break-words ${f.long ? "whitespace-pre-wrap leading-relaxed" : "font-medium"}`}>
                        {f.value}
                      </span>
                    </div>
                  ))}
                  {gps && (
                    <div className="px-4 py-3 sm:col-span-2 bg-slate-50/40">
                      <span className="text-[10px] uppercase font-bold tracking-wider text-slate-500 block mb-1">GPS location</span>
                      <span className="text-sm text-slate-800 font-mono">{gps}</span>
                    </div>
                  )}
                </div>
              ) : (
                <p className="text-xs text-slate-500 italic m-0 py-2">No additional fields recorded.</p>
              )
            )}
          </div>

          {/* Attachments Section */}
          <div className="pt-4 border-t border-slate-200">
            <AttachmentViewer attachments={attachments} title="Record Attachments" requireTeamAccess />
          </div>

          {/* Verification & Escalation History */}
          <div className="pt-4 border-t border-slate-200 space-y-2.5">
            <span className="text-[11px] font-bold text-slate-600 uppercase tracking-wider block">
              Verification &amp; escalation history ({history.length})
            </span>
            {historyQuery.isLoading ? (
              <p className="text-xs text-slate-400 m-0">Loading history…</p>
            ) : history.length ? (
              <div className="space-y-2">
                {history.map((item) => {
                  const targetLabel = [
                    item.target_department_name,
                    item.target_supervisor_name,
                    item.target_admin_name,
                  ].filter(Boolean).join(" · ");
                  return (
                    <div key={item.verification_log_id} className="rounded-xl border border-slate-200 bg-slate-50/70 px-3.5 py-2.5 text-xs">
                      <div className="flex flex-wrap items-center justify-between gap-2">
                        <div className="flex flex-wrap items-center gap-1.5">
                          {item.from_status && (
                            <>
                              <span className="font-semibold text-slate-500">{item.from_status.replaceAll("_", " ")}</span>
                              <span className="text-slate-400">→</span>
                            </>
                          )}
                          <span className="font-bold text-slate-900">{item.to_status.replaceAll("_", " ")}</span>
                          {item.escalation_type && (
                            <span className="px-2 py-0.5 rounded-full text-[10px] font-bold bg-indigo-50 text-indigo-700 border border-indigo-200">
                              {item.escalation_type === "STATE_NODAL"
                                ? "STATE NODAL"
                                : item.escalation_type === "DISTRICT_NODAL"
                                  ? "DISTRICT NODAL"
                                  : "INTER-DEPT"}
                            </span>
                          )}
                        </div>
                        <span className="text-[10px] text-slate-500">
                          {item.changed_at ? formatDateCell(String(item.changed_at).slice(0, 16).replace("T", " ")) : "—"}
                        </span>
                      </div>
                      {(item.supervisor_name || targetLabel) && (
                        <div className="text-[11px] text-slate-500 mt-1">
                          {item.supervisor_name ? `By ${item.supervisor_name}` : ""}
                          {item.supervisor_department ? ` (${item.supervisor_department})` : ""}
                          {targetLabel ? ` · To ${targetLabel}` : ""}
                        </div>
                      )}
                      {item.remarks && (
                        <p className="text-xs text-slate-700 m-0 mt-1 leading-relaxed">{item.remarks}</p>
                      )}
                    </div>
                  );
                })}
              </div>
            ) : (
              <p className="text-xs text-slate-400 italic m-0">No status changes recorded yet.</p>
            )}
          </div>
        </div>

        {/* Fixed Footer */}
        <div className="shrink-0 px-6 py-3.5 border-t border-slate-200 bg-slate-50 flex items-center justify-end gap-2">
          <button
            type="button"
            className="px-5 py-2 rounded-lg border border-slate-300 text-xs font-bold text-slate-700 bg-white hover:bg-slate-100 cursor-pointer transition-colors"
            onClick={onClose}
          >
            Close
          </button>
        </div>
      </div>
    </div>
  );
}
