import React, { useState } from "react";

const CAT_LABELS = {
  training: "User manual",
  advisory: "Public advisory",
  circular: "Official circular",
};

export default function ResourceManagerPanel({
  resources,
  onAddResource,
  onDeleteResource,
  isAdmin = true,
}) {
  const [panelOpen, setPanelOpen] = useState(false);
  const [formData, setFormData] = useState({
    title: "",
    cat: "training",
    desc: "",
    url: "",
    tag: "",
  });

  if (!isAdmin) return null;

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!formData.title.trim()) return;

    onAddResource({
      title: formData.title.trim(),
      cat: formData.cat,
      desc: formData.desc.trim(),
      url: formData.url.trim() || "#",
      tag: formData.tag.trim() || "NOHM",
      subtitle: formData.cat === "training" ? "Field Training Guide" : "Official Notice",
      meta: [
        { label: "Format", value: "PDF" },
        { label: "Audience", value: "Portal users" },
      ],
    });

    setFormData({
      title: "",
      cat: "training",
      desc: "",
      url: "",
      tag: "",
    });
  };

  const handleDelete = (id, title) => {
    if (window.confirm(`Are you sure you want to remove "${title}"?`)) {
      onDeleteResource(id);
    }
  };

  return (
    <>
      {/* Super-admin edit strip */}
      <div className="flex items-center justify-between flex-wrap gap-3 bg-[#b85c78]/8 border border-dashed border-[#b85c78]/40 rounded-xl px-4 py-3 mb-5">
        <span className="text-xs md:text-sm text-[#b85c78] font-bold">
          <b className="text-slate-900 font-extrabold">Resource Manager</b> — Add new training material, advisories or circulars, or manage existing entries.
        </span>
        <button
          className="inline-flex items-center gap-1.5 bg-[#b85c78] hover:bg-[#a04d68] text-white px-4 py-2 rounded-lg text-xs font-bold shadow-xs hover:shadow-sm transition-all hover:-translate-y-0.5 cursor-pointer border-0"
          type="button"
          onClick={() => setPanelOpen((open) => !open)}
        >
          <svg
            xmlns="http://www.w3.org/2000/svg"
            width="14"
            height="14"
            viewBox="0 0 24 24"
            fill="none"
            stroke="currentColor"
            strokeWidth="2.4"
            strokeLinecap="round"
            strokeLinejoin="round"
          >
            <path d="M12 20h9" />
            <path d="M16.5 3.5a2.121 2.121 0 0 1 3 3L7 19l-4 1 1-4Z" />
          </svg>
          {panelOpen ? "Close Manager" : "Manage resources"}
        </button>
      </div>

      {/* Resource-manager panel */}
      {panelOpen && (
        <div className="bg-white border border-[#e2dad5] rounded-2xl p-5 md:p-6 mb-5.5 shadow-sm animate-fadeIn">
          <h4 className="text-sm md:text-base font-extrabold text-slate-900 mb-3.5 flex items-center justify-between">
            <span>Add / Manage Resources</span>
            <button
              className="bg-transparent border-0 text-slate-400 hover:text-slate-900 cursor-pointer text-xl p-1 leading-none"
              type="button"
              onClick={() => setPanelOpen(false)}
              title="Close panel"
            >
              ×
            </button>
          </h4>

          <form className="grid grid-cols-1 md:grid-cols-2 gap-3 mb-4" onSubmit={handleSubmit}>
            <input
              type="text"
              name="title"
              placeholder="Resource title (e.g., Avian Surveillance SOP 2026)"
              required
              className="w-full px-3 py-2 border border-[#e2dad5] rounded-lg text-xs md:text-sm text-slate-900 bg-white focus:outline-none focus:border-[#b85c78] focus:ring-2 focus:ring-[#b85c78]/20 transition-all"
              value={formData.title}
              onChange={(e) => setFormData({ ...formData, title: e.target.value })}
            />

            <select
              name="cat"
              required
              className="w-full px-3 py-2 border border-[#e2dad5] rounded-lg text-xs md:text-sm text-slate-900 bg-white focus:outline-none focus:border-[#b85c78] focus:ring-2 focus:ring-[#b85c78]/20 transition-all cursor-pointer"
              value={formData.cat}
              onChange={(e) => setFormData({ ...formData, cat: e.target.value })}
            >
              <option value="training">User manual</option>
              <option value="advisory">Public advisory</option>
              <option value="circular">Official circular</option>
            </select>

            <textarea
              name="desc"
              placeholder="Short description of this resource and key audience instructions"
              className="w-full md:col-span-2 px-3 py-2 border border-[#e2dad5] rounded-lg text-xs md:text-sm text-slate-900 bg-white focus:outline-none focus:border-[#b85c78] focus:ring-2 focus:ring-[#b85c78]/20 transition-all min-h-[64px]"
              value={formData.desc}
              onChange={(e) => setFormData({ ...formData, desc: e.target.value })}
            />

            <input
              type="text"
              name="url"
              placeholder="PDF URL or document link (e.g. /assets/docs/manual.pdf)"
              className="w-full px-3 py-2 border border-[#e2dad5] rounded-lg text-xs md:text-sm text-slate-900 bg-white focus:outline-none focus:border-[#b85c78] focus:ring-2 focus:ring-[#b85c78]/20 transition-all"
              value={formData.url}
              onChange={(e) => setFormData({ ...formData, url: e.target.value })}
            />

            <input
              type="text"
              name="tag"
              placeholder="Owner tag (e.g. NOHM, WHO, NCDC, ICMR, DAHD)"
              className="w-full px-3 py-2 border border-[#e2dad5] rounded-lg text-xs md:text-sm text-slate-900 bg-white focus:outline-none focus:border-[#b85c78] focus:ring-2 focus:ring-[#b85c78]/20 transition-all"
              value={formData.tag}
              onChange={(e) => setFormData({ ...formData, tag: e.target.value })}
            />

            <button
              className="md:col-span-2 justify-self-end bg-[#b85c78] hover:bg-[#a04d68] text-white border-0 px-5 py-2.5 rounded-lg text-xs font-bold cursor-pointer transition-all shadow-xs"
              type="submit"
            >
              + Add resource
            </button>
          </form>

          <div className="border-t border-[#efe9e5]">
            {resources.map((r) => (
              <div
                className="grid grid-cols-[1fr_auto_auto] gap-3 py-3 px-1 border-b border-[#efe9e5] items-center"
                key={r.id}
              >
                <div>
                  <div className="text-xs md:text-sm font-bold text-slate-900">
                    {r.title}
                  </div>
                  <div className="text-[11px] text-slate-400 mt-0.5">
                    {r.tag ? `${r.tag} · ` : ""}
                    {r.url}
                  </div>
                </div>
                <span className="text-[10px] font-extrabold tracking-wider uppercase px-2.5 py-1 rounded-full bg-[#b85c78]/10 text-[#b85c78]">
                  {CAT_LABELS[r.cat] || r.cat}
                </span>
                <button
                  className="bg-white hover:bg-red-50 text-red-600 border border-red-200 hover:border-red-300 px-3 py-1 rounded-md text-xs font-bold transition-all cursor-pointer"
                  type="button"
                  onClick={() => handleDelete(r.id, r.title)}
                  title="Delete resource"
                >
                  Delete
                </button>
              </div>
            ))}
          </div>
        </div>
      )}
    </>
  );
}
