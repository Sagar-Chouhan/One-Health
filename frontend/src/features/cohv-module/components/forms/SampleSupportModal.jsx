import React, { useState, useEffect } from "react";
import { apiGet, apiAuthPost } from "../../../../lib/api.js";
import AttachmentUpload from "../../../../components/common/AttachmentUpload.jsx";

export default function SampleSupportModal({ onClose, onSuccess }) {
  const [sampleTypes, setSampleTypes] = useState([]);
  const [formData, setFormData] = useState({
    sample_type_id: 1,
    sample_date: new Date().toISOString().split("T")[0],
    sample_count: 5,
  });

  const [attachments, setAttachments] = useState({
    photos: [],
    videos: [],
    documents: [],
  });

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    let mounted = true;
    apiGet("/api/sample-support/types")
      .then((types) => {
        if (mounted && Array.isArray(types) && types.length > 0) {
          setSampleTypes(types);
          setFormData((prev) => ({
            ...prev,
            sample_type_id: types[0].sample_type_id,
          }));
        }
      })
      .catch(() => {
        // Fallback gracefully
      });
    return () => {
      mounted = false;
    };
  }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError("");

    try {
      const fd = new FormData();
      fd.append("sample_type_id", String(formData.sample_type_id));
      fd.append("sample_date", formData.sample_date);
      fd.append("sample_count", String(formData.sample_count));
      fd.append("gps_unavailable_reason", "Web portal submission");

      // Append optional files
      attachments.photos.forEach((f) => fd.append("photos", f));
      attachments.videos.forEach((f) => fd.append("videos", f));
      attachments.documents.forEach((f) => fd.append("documents", f));

      const res = await apiAuthPost("/api/sample-support", fd);
      onSuccess?.(res);
      onClose();
    } catch (err) {
      setError(err.message || "Failed to submit sample support record.");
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
              Submit Sample Collection Support
            </h3>
            <p className="text-xs text-slate-500 m-0 mt-0.5">
              Module 4 · Sample Collection with optional sample photos, packaging videos, and lab manifests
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
                  Sample Type *
                </label>
                <select
                  className="px-3 py-2 rounded-lg border border-slate-300 text-xs md:text-sm text-slate-900 bg-white focus:outline-none focus:border-[#0f766e]"
                  value={formData.sample_type_id}
                  onChange={(e) => setFormData({ ...formData, sample_type_id: parseInt(e.target.value) || 1 })}
                >
                  {sampleTypes.length > 0 ? (
                    sampleTypes.map((st) => (
                      <option key={st.sample_type_id} value={st.sample_type_id}>
                        {st.sample_type_name}
                      </option>
                    ))
                  ) : (
                    <>
                      <option value="1">Human samples</option>
                      <option value="2">Livestock samples</option>
                      <option value="3">Poultry samples</option>
                      <option value="4">Companion animal samples</option>
                      <option value="5">Wildlife samples</option>
                      <option value="6">Water samples</option>
                      <option value="7">Food samples</option>
                      <option value="8">Environmental samples</option>
                      <option value="9">Other</option>
                    </>
                  )}
                </select>
              </div>

              <div className="flex flex-col gap-1.5">
                <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                  Collection Date *
                </label>
                <input
                  type="date"
                  required
                  className="px-3 py-2 rounded-lg border border-slate-300 text-xs md:text-sm text-slate-900 focus:outline-none focus:border-[#0f766e]"
                  value={formData.sample_date}
                  onChange={(e) => setFormData({ ...formData, sample_date: e.target.value })}
                />
              </div>
            </div>

            <div className="flex flex-col gap-1.5">
              <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                Sample Count (Vials / Units) *
              </label>
              <input
                type="number"
                min="1"
                required
                className="px-3 py-2 rounded-lg border border-slate-300 text-xs md:text-sm text-slate-900 focus:outline-none focus:border-[#0f766e]"
                value={formData.sample_count}
                onChange={(e) => setFormData({ ...formData, sample_count: parseInt(e.target.value) || 1 })}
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
              {loading ? "Submitting…" : "Submit Sample Record"}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
