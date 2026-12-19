import React, { useState } from "react";
import AttachmentUpload from "../../../../components/common/AttachmentUpload.jsx";

const IMAGE_PRESETS = [
  { label: "Village Dairy", url: "/assets/img/india-milking.jpg" },
  { label: "Cattle Herd", url: "/assets/img/india-cows-path.jpg" },
  { label: "Rural Field", url: "/assets/img/india-field.jpg" },
  {
    label: "Livestock Management",
    url: "https://upload.wikimedia.org/wikipedia/commons/thumb/a/ae/Goat_rearing_rural_woman_India_village_livestock_management.jpg/1280px-Goat_rearing_rural_woman_India_village_livestock_management.jpg",
  },
];

export default function AddStoryModal({ onClose, onSubmit }) {
  const [attachments, setAttachments] = useState({
    photos: [],
    videos: [],
    documents: [],
  });
  const [formData, setFormData] = useState({
    title: "",
    level: "block",
    loc: "",
    cover: IMAGE_PRESETS[0].url,
    desc: "",
    by: "",
    m1_val: "",
    m1_lbl: "",
    m2_val: "",
    m2_lbl: "",
    m3_val: "",
    m3_lbl: "",
  });

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!formData.title.trim()) return;

    const metrics = [];
    if (formData.m1_val && formData.m1_lbl) {
      metrics.push({ n: formData.m1_val.trim(), l: formData.m1_lbl.trim() });
    }
    if (formData.m2_val && formData.m2_lbl) {
      metrics.push({ n: formData.m2_val.trim(), l: formData.m2_lbl.trim() });
    }
    if (formData.m3_val && formData.m3_lbl) {
      metrics.push({ n: formData.m3_val.trim(), l: formData.m3_lbl.trim() });
    }
    if (metrics.length === 0) {
      metrics.push(
        { n: "100%", l: "Success" },
        { n: "0", l: "Spillover" },
        { n: "1", l: "Intervention" }
      );
    }

    onSubmit({
      title: formData.title.trim(),
      level: formData.level,
      loc: formData.loc.trim() || "Telangana · India",
      cover: formData.cover || IMAGE_PRESETS[0].url,
      desc: formData.desc.trim(),
      by: formData.by.trim() || "District One Health Cell",
      metrics,
      source: "official",
      attachments,
    });

    onClose();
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
        <div className="p-4.5 md:p-6 border-b border-[#e2dad5] flex items-center justify-between">
          <h3 className="text-base md:text-lg font-extrabold text-slate-900 m-0">
            Add One Health Success Story
          </h3>
          <button
            type="button"
            className="bg-transparent border-0 text-slate-400 hover:text-slate-900 text-2xl leading-none cursor-pointer p-1"
            onClick={onClose}
            aria-label="Close"
          >
            ×
          </button>
        </div>

        <form onSubmit={handleSubmit}>
          <div className="p-4.5 md:p-6 flex flex-col gap-3.5">
            <div className="flex flex-col gap-1.5">
              <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                Story Title *
              </label>
              <input
                type="text"
                required
                className="px-3 py-2 rounded-lg border border-[#e2dad5] text-xs md:text-sm text-slate-900 bg-white focus:outline-none focus:border-[#0f766e] focus:ring-2 focus:ring-[#0f766e]/20 transition-all"
                placeholder="e.g. Kotagiri — early vector control reduced KFD spread"
                value={formData.title}
                onChange={(e) => setFormData({ ...formData, title: e.target.value })}
              />
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
              <div className="flex flex-col gap-1.5">
                <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                  Administrative Level *
                </label>
                <select
                  className="px-3 py-2 rounded-lg border border-[#e2dad5] text-xs md:text-sm text-slate-900 bg-white focus:outline-none focus:border-[#0f766e] focus:ring-2 focus:ring-[#0f766e]/20 transition-all cursor-pointer"
                  value={formData.level}
                  onChange={(e) => setFormData({ ...formData, level: e.target.value })}
                >
                  <option value="block">Block Level</option>
                  <option value="district">District Level</option>
                  <option value="state">State Level</option>
                  <option value="national">National Level</option>
                </select>
              </div>

              <div className="flex flex-col gap-1.5">
                <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                  Location *
                </label>
                <input
                  type="text"
                  required
                  className="px-3 py-2 rounded-lg border border-[#e2dad5] text-xs md:text-sm text-slate-900 bg-white focus:outline-none focus:border-[#0f766e] focus:ring-2 focus:ring-[#0f766e]/20 transition-all"
                  placeholder="e.g. Ramayampet · Medak · Telangana"
                  value={formData.loc}
                  onChange={(e) => setFormData({ ...formData, loc: e.target.value })}
                />
              </div>
            </div>

            <div className="flex flex-col gap-1.5">
              <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                Cover Photo Image
              </label>
              <div className="flex gap-2 flex-wrap mb-1">
                {IMAGE_PRESETS.map((preset, idx) => (
                  <button
                    key={idx}
                    type="button"
                    className={`px-2.5 py-1 rounded-md text-xs font-medium cursor-pointer transition-all ${
                      formData.cover === preset.url
                        ? "border-2 border-[#0f766e] bg-teal-50 text-teal-900 font-bold"
                        : "border border-[#e2dad5] bg-white text-slate-700 hover:bg-slate-50"
                    }`}
                    onClick={() => setFormData({ ...formData, cover: preset.url })}
                  >
                    {preset.label}
                  </button>
                ))}
              </div>
              <input
                type="text"
                className="px-3 py-2 rounded-lg border border-[#e2dad5] text-xs md:text-sm text-slate-900 bg-white focus:outline-none focus:border-[#0f766e] focus:ring-2 focus:ring-[#0f766e]/20 transition-all"
                placeholder="Or enter custom image URL"
                value={formData.cover}
                onChange={(e) => setFormData({ ...formData, cover: e.target.value })}
              />
            </div>

            <div className="flex flex-col gap-1.5">
              <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                Story Description &amp; Impact *
              </label>
              <textarea
                required
                rows={3}
                className="px-3 py-2 rounded-lg border border-[#e2dad5] text-xs md:text-sm text-slate-900 bg-white focus:outline-none focus:border-[#0f766e] focus:ring-2 focus:ring-[#0f766e]/20 transition-all min-h-[70px]"
                placeholder="Describe the cross-pillar One Health action taken, team coordination, and positive outcome achieved..."
                value={formData.desc}
                onChange={(e) => setFormData({ ...formData, desc: e.target.value })}
              />
            </div>

            <div className="flex flex-col gap-1.5">
              <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                Contributed By *
              </label>
              <input
                type="text"
                required
                className="px-3 py-2 rounded-lg border border-[#e2dad5] text-xs md:text-sm text-slate-900 bg-white focus:outline-none focus:border-[#0f766e] focus:ring-2 focus:ring-[#0f766e]/20 transition-all"
                placeholder="e.g. Medak DHO / Ramayampet BMO / COHV Team"
                value={formData.by}
                onChange={(e) => setFormData({ ...formData, by: e.target.value })}
              />
            </div>

            <div className="flex flex-col gap-1.5">
              <label className="text-xs font-bold text-slate-700 uppercase tracking-wide">
                Key Outcome Metrics (3 Metrics)
              </label>
              <div className="grid grid-cols-3 gap-2">
                <div className="flex flex-col gap-1">
                  <input
                    type="text"
                    className="px-2.5 py-1.5 rounded-md border border-[#e2dad5] text-xs text-slate-900 bg-white"
                    placeholder="Val 1 (e.g. 240)"
                    value={formData.m1_val}
                    onChange={(e) => setFormData({ ...formData, m1_val: e.target.value })}
                  />
                  <input
                    type="text"
                    className="px-2.5 py-1.5 rounded-md border border-[#e2dad5] text-xs text-slate-900 bg-white"
                    placeholder="Label 1 (e.g. Calves)"
                    value={formData.m1_lbl}
                    onChange={(e) => setFormData({ ...formData, m1_lbl: e.target.value })}
                  />
                </div>
                <div className="flex flex-col gap-1">
                  <input
                    type="text"
                    className="px-2.5 py-1.5 rounded-md border border-[#e2dad5] text-xs text-slate-900 bg-white"
                    placeholder="Val 2 (e.g. -81%)"
                    value={formData.m2_val}
                    onChange={(e) => setFormData({ ...formData, m2_val: e.target.value })}
                  />
                  <input
                    type="text"
                    className="px-2.5 py-1.5 rounded-md border border-[#e2dad5] text-xs text-slate-900 bg-white"
                    placeholder="Label 2 (e.g. Turnaround)"
                    value={formData.m2_lbl}
                    onChange={(e) => setFormData({ ...formData, m2_lbl: e.target.value })}
                  />
                </div>
                <div className="flex flex-col gap-1">
                  <input
                    type="text"
                    className="px-2.5 py-1.5 rounded-md border border-[#e2dad5] text-xs text-slate-900 bg-white"
                    placeholder="Val 3 (e.g. 0)"
                    value={formData.m3_val}
                    onChange={(e) => setFormData({ ...formData, m3_val: e.target.value })}
                  />
                  <input
                    type="text"
                    className="px-2.5 py-1.5 rounded-md border border-[#e2dad5] text-xs text-slate-900 bg-white"
                    placeholder="Label 3 (e.g. Cases)"
                    value={formData.m3_lbl}
                    onChange={(e) => setFormData({ ...formData, m3_lbl: e.target.value })}
                  />
                </div>
              </div>
            </div>

            {/* Reusable Attachment Component */}
            <AttachmentUpload
              photos={attachments.photos}
              videos={attachments.videos}
              documents={attachments.documents}
              onChange={setAttachments}
            />
          </div>

          <div className="p-4 md:p-5 border-t border-[#e2dad5] flex justify-end gap-2.5 bg-slate-50 rounded-b-2xl">
            <button
              type="button"
              className="px-4.5 py-2 rounded-lg border border-[#e2dad5] text-xs font-bold text-slate-700 bg-white hover:bg-slate-50 cursor-pointer"
              onClick={onClose}
            >
              Cancel
            </button>
            <button
              type="submit"
              className="px-5 py-2 rounded-lg bg-[#0f766e] hover:bg-[#0b5951] text-white text-xs font-bold cursor-pointer border-0 shadow-xs"
            >
              Publish Story
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
