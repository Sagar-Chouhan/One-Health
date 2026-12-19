import React, { useState } from "react";
import { apiAuthPost } from "../../../../lib/api.js";
import AttachmentUpload from "../../../../components/common/AttachmentUpload.jsx";

export default function AwarenessModal({ onClose, onSuccess }) {
  const [formData, setFormData] = useState({
    awareness_activity_id: 1,
    activity_date: new Date().toISOString().split("T")[0],
    village_lgd_code: 1,
    people_reached: 35,
    topic_other: "Rabies Prevention & Responsible Pet Ownership",
  });

  const [attachments, setAttachments] = useState({
    photos: [],
    videos: [],
    documents: [],
  });

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError("");

    try {
      const fd = new FormData();
      fd.append("awareness_activity_id", String(formData.awareness_activity_id));
      fd.append("activity_date", formData.activity_date);
      fd.append("village_lgd_code", String(formData.village_lgd_code));
      fd.append("people_reached", String(formData.people_reached || 0));
      fd.append("topic_other", formData.topic_other);

      // Append optional files
      attachments.photos.forEach((f) => fd.append("photos", f));
      attachments.videos.forEach((f) => fd.append("videos", f));
      attachments.documents.forEach((f) => fd.append("documents", f));

      const res = await apiAuthPost("/api/awareness-activities", fd);
      onSuccess?.(res);
      onClose();
    } catch (err) {
      setError(err.message || "Failed to submit awareness activity.");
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
              Submit Awareness Activity
            </h3>
            <p className="text-xs text-slate-500 m-0 mt-0.5">
              Module 3 · Community sessions with optional campaign photos, event video, and attendance sheets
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
                Campaign / Session Topic *
              </label>
              <input
                type="text"
                required
                className="px-3 py-2 rounded-lg border border-slate-300 text-xs md:text-sm text-slate-900 focus:outline-none focus:border-[#0f766e]"
                placeholder="e.g. Village Meeting on Avian Influenza Prevention"
                value={formData.topic_other}
                onChange={(e) => setFormData({ ...formData, topic_other: e.target.value })}
              />
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
              <div className="flex flex-col gap-1.5">
                <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                  Activity Date *
                </label>
                <input
                  type="date"
                  required
                  className="px-3 py-2 rounded-lg border border-slate-300 text-xs md:text-sm text-slate-900 focus:outline-none focus:border-[#0f766e]"
                  value={formData.activity_date}
                  onChange={(e) => setFormData({ ...formData, activity_date: e.target.value })}
                />
              </div>

              <div className="flex flex-col gap-1.5">
                <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                  People Reached (Attendees) *
                </label>
                <input
                  type="number"
                  min="1"
                  required
                  className="px-3 py-2 rounded-lg border border-slate-300 text-xs md:text-sm text-slate-900 focus:outline-none focus:border-[#0f766e]"
                  value={formData.people_reached}
                  onChange={(e) => setFormData({ ...formData, people_reached: parseInt(e.target.value) || 0 })}
                />
              </div>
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
              {loading ? "Submitting…" : "Submit Activity"}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
