import React, { useState } from "react";
import { apiAuthPost } from "../../../../lib/api.js";
import AttachmentUpload from "../../../../components/common/AttachmentUpload.jsx";

export default function CapacityBuildingModal({ onClose, onSuccess }) {
  const [trainingType, setTrainingType] = useState("imparted"); // 'imparted' or 'attended'
  const [formData, setFormData] = useState({
    training_id: 1,
    training_date: new Date().toISOString().split("T")[0],
    organised_by: "District Health Society / One Health Cell",
    duration: "Full Day (6 hours)",
    remarks: "Interactive training session on cross-sectoral disease surveillance and reporting.",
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

    const endpoint =
      trainingType === "imparted"
        ? "/api/capacity-building/training-imparted"
        : "/api/capacity-building/training-attended";

    try {
      const fd = new FormData();
      fd.append("training_id", String(formData.training_id));
      fd.append("training_date", formData.training_date);
      fd.append("organised_by", formData.organised_by);
      fd.append("duration", formData.duration);
      fd.append("remarks", formData.remarks);

      // Append optional files
      attachments.photos.forEach((f) => fd.append("photos", f));
      attachments.videos.forEach((f) => fd.append("videos", f));
      attachments.documents.forEach((f) => fd.append("documents", f));

      const res = await apiAuthPost(endpoint, fd);
      onSuccess?.(res);
      onClose();
    } catch (err) {
      setError(err.message || "Failed to submit training record.");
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
              Submit Capacity Building Record
            </h3>
            <p className="text-xs text-slate-500 m-0 mt-0.5">
              Module 5 · Training with optional session photos, video clips, and certificates/manuals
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

            {/* Type Switcher */}
            <div className="flex gap-2 p-1 bg-slate-100 rounded-lg w-fit">
              <button
                type="button"
                className={`px-3 py-1.5 rounded-md text-xs font-bold transition-all ${
                  trainingType === "imparted"
                    ? "bg-white text-slate-900 shadow-xs"
                    : "text-slate-600 hover:text-slate-900"
                }`}
                onClick={() => setTrainingType("imparted")}
              >
                Training Imparted (Conducted)
              </button>
              <button
                type="button"
                className={`px-3 py-1.5 rounded-md text-xs font-bold transition-all ${
                  trainingType === "attended"
                    ? "bg-white text-slate-900 shadow-xs"
                    : "text-slate-600 hover:text-slate-900"
                }`}
                onClick={() => setTrainingType("attended")}
              >
                Training Attended
              </button>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
              <div className="flex flex-col gap-1.5">
                <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                  Training Program *
                </label>
                <select
                  className="px-3 py-2 rounded-lg border border-slate-300 text-xs md:text-sm text-slate-900 bg-white focus:outline-none focus:border-[#0f766e]"
                  value={formData.training_id}
                  onChange={(e) => setFormData({ ...formData, training_id: parseInt(e.target.value) || 1 })}
                >
                  <option value="1">One Health Field Surveillance &amp; Early Warning</option>
                  <option value="2">Zoonotic Disease Outbreak Investigation</option>
                  <option value="3">Community Outbreak Response &amp; Biosafety</option>
                  <option value="4">Digital OneHealth Reporting &amp; Diagnostics</option>
                </select>
              </div>

              <div className="flex flex-col gap-1.5">
                <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                  Training Date *
                </label>
                <input
                  type="date"
                  required
                  className="px-3 py-2 rounded-lg border border-slate-300 text-xs md:text-sm text-slate-900 focus:outline-none focus:border-[#0f766e]"
                  value={formData.training_date}
                  onChange={(e) => setFormData({ ...formData, training_date: e.target.value })}
                />
              </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
              <div className="flex flex-col gap-1.5">
                <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                  Organised By
                </label>
                <input
                  type="text"
                  className="px-3 py-2 rounded-lg border border-slate-300 text-xs text-slate-900"
                  value={formData.organised_by}
                  onChange={(e) => setFormData({ ...formData, organised_by: e.target.value })}
                />
              </div>

              <div className="flex flex-col gap-1.5">
                <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                  Duration
                </label>
                <input
                  type="text"
                  className="px-3 py-2 rounded-lg border border-slate-300 text-xs text-slate-900"
                  value={formData.duration}
                  onChange={(e) => setFormData({ ...formData, duration: e.target.value })}
                />
              </div>
            </div>

            <div className="flex flex-col gap-1.5">
              <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                Remarks &amp; Key Takeaways
              </label>
              <textarea
                rows={2}
                className="px-3 py-2 rounded-lg border border-slate-300 text-xs md:text-sm text-slate-900 focus:outline-none focus:border-[#0f766e]"
                value={formData.remarks}
                onChange={(e) => setFormData({ ...formData, remarks: e.target.value })}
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
              {loading ? "Submitting…" : `Submit Training ${trainingType === "imparted" ? "Imparted" : "Attended"}`}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
