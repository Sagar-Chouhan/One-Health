import React, { useEffect, useState } from "react";
import { apiAuthGet, apiAuthPost } from "@/lib/api.js";
import AttachmentUpload from "@/components/common/AttachmentUpload.jsx";

export default function EventReportModal({ onClose, onSuccess }) {
  const [formData, setFormData] = useState({
    title: "",
    event_type: "ZOONOTIC_SUSPECT",
    event_date: new Date().toISOString().split("T")[0],
    village: "Patancheru",
    location_type: "",
    description: "",
    affected_count: 1,
    mortality_count: 0,
  });

  const [attachments, setAttachments] = useState({
    photos: [],
    videos: [],
    documents: [],
  });

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [locationTypes, setLocationTypes] = useState([]);

  useEffect(() => {
    const controller = new AbortController();
    apiAuthGet("/api/events/form-metadata", {}, { signal: controller.signal })
      .then(({ location_types }) => setLocationTypes(location_types))
      .catch(() => {
        if (!controller.signal.aborted) setLocationTypes(null);
      });
    return () => controller.abort();
  }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!formData.title.trim()) {
      setError("Please provide an event title.");
      return;
    }

    setLoading(true);
    setError("");

    try {
      const fd = new FormData();
      fd.append("title", formData.title);
      fd.append("event_type", formData.event_type);
      fd.append("event_date", formData.event_date);
      fd.append("village", formData.village);
      fd.append("location_type", formData.location_type);
      fd.append("description", formData.description);
      fd.append("affected_count", String(formData.affected_count || 0));
      fd.append("mortality_count", String(formData.mortality_count || 0));

      // Append optional files
      attachments.photos.forEach((f) => fd.append("photos", f));
      attachments.videos.forEach((f) => fd.append("videos", f));
      attachments.documents.forEach((f) => fd.append("documents", f));

      const res = await apiAuthPost("/api/events", fd);
      onSuccess?.(res);
      onClose();
    } catch (err) {
      setError(err.message || "Failed to submit event report.");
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
              Submit Event Report
            </h3>
            <p className="text-xs text-slate-500 m-0 mt-0.5">
              Module 1 · Report Event with optional photo, video, and doc attachments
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

            <div className="flex flex-col gap-1.5">
              <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                Event Title *
              </label>
              <input
                type="text"
                required
                className="px-3 py-2 rounded-lg border border-slate-300 text-xs md:text-sm text-slate-900 focus:outline-none focus:border-[#0f766e] focus:ring-2 focus:ring-[#0f766e]/20"
                placeholder="e.g. Unexplained poultry mortality in backyard flock"
                value={formData.title}
                onChange={(e) => setFormData({ ...formData, title: e.target.value })}
              />
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
              <div className="flex flex-col gap-1.5">
                <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                  Event Type *
                </label>
                <select
                  className="px-3 py-2 rounded-lg border border-slate-300 text-xs md:text-sm text-slate-900 bg-white focus:outline-none focus:border-[#0f766e]"
                  value={formData.event_type}
                  onChange={(e) => setFormData({ ...formData, event_type: e.target.value })}
                >
                  <option value="ZOONOTIC_SUSPECT">Zoonotic Suspect</option>
                  <option value="UNUSUAL_MORTALITY">Unusual Mortality</option>
                  <option value="CLUSTER_FEVER">Fever Cluster</option>
                  <option value="ENVIRONMENTAL_HAZARD">Environmental Hazard</option>
                </select>
              </div>

              <div className="flex flex-col gap-1.5">
                <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                  Event Date *
                </label>
                <input
                  type="date"
                  required
                  className="px-3 py-2 rounded-lg border border-slate-300 text-xs md:text-sm text-slate-900 focus:outline-none focus:border-[#0f766e]"
                  value={formData.event_date}
                  onChange={(e) => setFormData({ ...formData, event_date: e.target.value })}
                />
              </div>
            </div>

            <label className="flex flex-col gap-1.5 text-xs font-bold text-slate-700">
              Type of Location *
              <select
                required
                className="px-3 py-2 rounded-lg border border-slate-300 text-xs text-slate-900 font-normal"
                value={formData.location_type}
                onChange={(e) => setFormData({ ...formData, location_type: e.target.value })}
              >
                <option value="">
                  {locationTypes === null ? "Unable to load location types" :
                    locationTypes.length ? "Select type of location" : "Loading location types…"}
                </option>
                {locationTypes?.map((type) => <option key={type} value={type}>{type}</option>)}
              </select>
            </label>

            <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
              <div className="flex flex-col gap-1.5">
                <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                  Village / Location
                </label>
                <input
                  type="text"
                  className="px-3 py-2 rounded-lg border border-slate-300 text-xs text-slate-900"
                  value={formData.village}
                  onChange={(e) => setFormData({ ...formData, village: e.target.value })}
                />
              </div>
              <div className="flex flex-col gap-1.5">
                <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                  Affected Count
                </label>
                <input
                  type="number"
                  min="0"
                  className="px-3 py-2 rounded-lg border border-slate-300 text-xs text-slate-900"
                  value={formData.affected_count}
                  onChange={(e) => setFormData({ ...formData, affected_count: parseInt(e.target.value) || 0 })}
                />
              </div>
              <div className="flex flex-col gap-1.5">
                <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                  Mortality Count
                </label>
                <input
                  type="number"
                  min="0"
                  className="px-3 py-2 rounded-lg border border-slate-300 text-xs text-slate-900"
                  value={formData.mortality_count}
                  onChange={(e) => setFormData({ ...formData, mortality_count: parseInt(e.target.value) || 0 })}
                />
              </div>
            </div>

            <div className="flex flex-col gap-1.5">
              <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                Clinical Observation &amp; Description
              </label>
              <textarea
                rows={2}
                className="px-3 py-2 rounded-lg border border-slate-300 text-xs md:text-sm text-slate-900 focus:outline-none focus:border-[#0f766e]"
                placeholder="Describe animal/human symptoms, timeline, and immediate measures taken..."
                value={formData.description}
                onChange={(e) => setFormData({ ...formData, description: e.target.value })}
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
              disabled={loading}
              className="px-5 py-2 rounded-lg bg-[#0f766e] hover:bg-[#0b5951] text-white text-xs font-bold cursor-pointer border-0 shadow-xs disabled:opacity-50 inline-flex items-center gap-1.5"
            >
              {loading ? "Submitting…" : "Submit Report"}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
