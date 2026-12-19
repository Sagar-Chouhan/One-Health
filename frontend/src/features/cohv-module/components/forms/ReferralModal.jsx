import React, { useState, useEffect } from "react";
import { apiAuthPost, apiAuthGet, apiGet } from "../../../../lib/api.js";
import AttachmentUpload from "../../../../components/common/AttachmentUpload.jsx";

const STREAM_OPTIONS = [
  { value: "HUMAN", label: "Human Health (PHC / CHC / Hospital)", badge: "Human" },
  { value: "ANIMAL", label: "Animal Health (Vet Dispensary / Polyclinic)", badge: "Animal" },
  { value: "ENVIRONMENT", label: "Environmental Health (Water / Sanitation / Lab)", badge: "Environment" },
  { value: "FOREST", label: "Forest & Wildlife (Veterinary / Wildlife Center)", badge: "Forest" },
];

export default function ReferralModal({ onClose, onSuccess }) {
  const [formData, setFormData] = useState({
    referral_stream: "HUMAN",
    referral_facility_id: "",
    referral_facility_name: "",
    is_other_facility: false,
    other_facility_name: "",
    reason_for_referral: "Suspected zoonotic case requiring higher-level diagnostic follow-up",
    referral_date: new Date().toISOString().split("T")[0],
    event_date: new Date().toISOString().split("T")[0],
  });

  const [facilities, setFacilities] = useState([]);
  const [facilitiesLoading, setFacilitiesLoading] = useState(false);
  const [facilitiesError, setFacilitiesError] = useState("");

  const [attachments, setAttachments] = useState({
    photos: [],
    videos: [],
    documents: [],
  });

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  // Fetch facility list directly from database whenever referral stream changes
  useEffect(() => {
    let active = true;
    setFacilitiesLoading(true);
    setFacilitiesError("");

    const fetchFacilities = async () => {
      try {
        let res;
        try {
          res = await apiAuthGet("/api/referrals/facilities", {
            stream: formData.referral_stream,
          });
        } catch {
          res = await apiGet("/api/referrals/facilities", {
            stream: formData.referral_stream,
          });
        }

        if (!active) return;
        const list = Array.isArray(res) ? res : res?.data || [];
        setFacilities(list);

        if (list.length > 0) {
          setFormData((prev) => {
            const match = list.find(
              (f) => f.referral_facility_id === prev.referral_facility_id
            );
            const chosen = match || list[0];
            return {
              ...prev,
              referral_facility_id: chosen.referral_facility_id,
              referral_facility_name: chosen.referral_facility_name,
              is_other_facility: Boolean(chosen.is_other),
            };
          });
        } else {
          setFormData((prev) => ({
            ...prev,
            referral_facility_id: "",
            referral_facility_name: "",
            is_other_facility: false,
          }));
        }
      } catch (err) {
        if (!active) return;
        setFacilitiesError("Could not load referral facilities from database.");
      } finally {
        if (active) setFacilitiesLoading(false);
      }
    };

    fetchFacilities();

    return () => {
      active = false;
    };
  }, [formData.referral_stream]);

  const handleFacilityChange = (e) => {
    const facId = Number(e.target.value);
    const sel = facilities.find((f) => f.referral_facility_id === facId);
    setFormData((prev) => ({
      ...prev,
      referral_facility_id: facId,
      referral_facility_name: sel ? sel.referral_facility_name : "",
      is_other_facility: Boolean(sel?.is_other),
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!formData.referral_facility_id) {
      setError("Please select a referral facility directly from the list.");
      return;
    }

    if (formData.is_other_facility && !formData.other_facility_name.trim()) {
      setError("Please specify the custom facility name.");
      return;
    }

    setLoading(true);
    setError("");

    try {
      const fd = new FormData();
      fd.append("referral_stream", formData.referral_stream);
      fd.append("referral_facility_id", String(formData.referral_facility_id));

      let clinicalReason = formData.reason_for_referral.trim();
      if (formData.is_other_facility && formData.other_facility_name.trim()) {
        clinicalReason = `[Facility: ${formData.other_facility_name.trim()}] ${clinicalReason}`;
      }
      fd.append("reason", clinicalReason);
      fd.append("reason_for_referral", clinicalReason);
      fd.append("referral_date", formData.referral_date);
      fd.append("event_date", formData.event_date);
      fd.append("gps_unavailable_reason", "Web portal submission");

      // Append optional files
      attachments.photos.forEach((f) => fd.append("photos", f));
      attachments.videos.forEach((f) => fd.append("videos", f));
      attachments.documents.forEach((f) => fd.append("documents", f));

      const res = await apiAuthPost("/api/referrals", fd);
      onSuccess?.(res);
      onClose();
    } catch (err) {
      setError(err.message || "Failed to submit referral.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div
      className="fixed inset-0 bg-slate-950/65 backdrop-blur-xs z-50 flex items-center justify-center p-4 animate-fadeIn"
      onClick={onClose}
    >
      <div
        className="bg-white rounded-2xl w-full max-w-xl max-h-[90vh] overflow-y-auto shadow-2xl flex flex-col"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="p-4.5 md:p-6 border-b border-slate-200 flex items-center justify-between">
          <div>
            <h3 className="text-base md:text-lg font-extrabold text-slate-900 m-0">
              Submit Referral &amp; Escalation
            </h3>
            <p className="text-xs text-slate-500 m-0 mt-0.5">
              Module 2 · Direct database referral facilities (Animal, Forest, Human, Environment)
            </p>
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

        <form onSubmit={handleSubmit}>
          <div className="p-4.5 md:p-6 flex flex-col gap-3.5">
            {error && (
              <div className="p-2.5 rounded-lg bg-red-50 border border-red-200 text-xs text-red-700 font-semibold">
                {error}
              </div>
            )}

            <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
              <div className="flex flex-col gap-1.5">
                <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                  Referral Stream *
                </label>
                <select
                  className="px-3 py-2 rounded-lg border border-slate-300 text-xs md:text-sm text-slate-900 bg-white focus:outline-none focus:border-[#0f766e]"
                  value={formData.referral_stream}
                  onChange={(e) =>
                    setFormData({ ...formData, referral_stream: e.target.value })
                  }
                >
                  {STREAM_OPTIONS.map((st) => (
                    <option key={st.value} value={st.value}>
                      {st.label}
                    </option>
                  ))}
                </select>
              </div>

              <div className="flex flex-col gap-1.5">
                <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                  Referral Date *
                </label>
                <input
                  type="date"
                  required
                  className="px-3 py-2 rounded-lg border border-slate-300 text-xs md:text-sm text-slate-900 focus:outline-none focus:border-[#0f766e]"
                  value={formData.referral_date}
                  onChange={(e) =>
                    setFormData({ ...formData, referral_date: e.target.value })
                  }
                />
              </div>
            </div>

            <div className="flex flex-col gap-1.5">
              <div className="flex items-center justify-between">
                <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                  Referred Facility / Institution (Direct from DB) *
                </label>
                {facilitiesLoading && (
                  <span className="text-[11px] text-[#0f766e] font-semibold animate-pulse">
                    Loading from DB…
                  </span>
                )}
              </div>

              {facilitiesError ? (
                <div className="p-2 rounded bg-amber-50 border border-amber-200 text-xs text-amber-800">
                  {facilitiesError}
                </div>
              ) : (
                <select
                  required
                  disabled={facilitiesLoading || facilities.length === 0}
                  className="px-3 py-2 rounded-lg border border-slate-300 text-xs md:text-sm text-slate-900 bg-white focus:outline-none focus:border-[#0f766e] disabled:bg-slate-100 disabled:text-slate-400"
                  value={formData.referral_facility_id}
                  onChange={handleFacilityChange}
                >
                  {facilities.map((fac) => (
                    <option
                      key={fac.referral_facility_id}
                      value={fac.referral_facility_id}
                    >
                      {fac.referral_facility_name}
                      {fac.is_other ? " (Other / Unlisted)" : ""}
                    </option>
                  ))}
                </select>
              )}

              {formData.is_other_facility && (
                <div className="flex flex-col gap-1 mt-1.5 animate-fadeIn">
                  <label className="text-[11px] font-bold text-slate-600">
                    Specify Facility Name / Organization *
                  </label>
                  <input
                    type="text"
                    required
                    placeholder="Enter institution name, e.g. Regional Wildlife Hospital"
                    className="px-3 py-1.5 rounded-lg border border-slate-300 text-xs text-slate-900 focus:outline-none focus:border-[#0f766e]"
                    value={formData.other_facility_name}
                    onChange={(e) =>
                      setFormData({
                        ...formData,
                        other_facility_name: e.target.value,
                      })
                    }
                  />
                </div>
              )}
            </div>

            <div className="flex flex-col gap-1.5">
              <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                Reason for Referral &amp; Clinical Summary *
              </label>
              <textarea
                required
                rows={2}
                className="px-3 py-2 rounded-lg border border-slate-300 text-xs md:text-sm text-slate-900 focus:outline-none focus:border-[#0f766e]"
                placeholder="Describe suspected diagnosis, severity, animal bite history, or lab tests required..."
                value={formData.reason_for_referral}
                onChange={(e) =>
                  setFormData({
                    ...formData,
                    reason_for_referral: e.target.value,
                  })
                }
              />
            </div>

            {/* Reusable Attachment Component */}
            <AttachmentUpload
              photos={attachments.photos}
              videos={attachments.videos}
              documents={attachments.documents}
              onChange={setAttachments}
              disabled={loading}
            />
          </div>

          <div className="p-4 md:p-5 border-t border-slate-200 flex justify-end gap-2.5 bg-slate-50 rounded-b-2xl">
            <button
              type="button"
              disabled={loading}
              className="px-4.5 py-2 rounded-lg border border-slate-300 text-xs font-bold text-slate-700 bg-white hover:bg-slate-50 cursor-pointer disabled:opacity-50"
              onClick={onClose}
            >
              Cancel
            </button>
            <button
              type="submit"
              disabled={loading || facilitiesLoading}
              className="px-5 py-2 rounded-lg bg-[#0f766e] hover:bg-[#0b5951] text-white text-xs font-bold cursor-pointer border-0 shadow-xs disabled:opacity-50 inline-flex items-center gap-1.5"
            >
              {loading ? "Submitting…" : "Submit Referral"}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
