import React, { useState, useMemo } from "react";
import AttachmentViewer from "../../../../components/common/AttachmentViewer.jsx";

const LEVELS = [
  { key: "all", label: "All", dotBg: "bg-[#1f2a44]", activeBg: "bg-[#1f2a44]" },
  { key: "national", label: "National", dotBg: "bg-[#8b5cf6]", activeBg: "bg-[#7c3aed]" },
  { key: "state", label: "State", dotBg: "bg-[#14b8a6]", activeBg: "bg-[#0f766e]" },
  { key: "district", label: "District", dotBg: "bg-[#b85c78]", activeBg: "bg-[#b85c78]" },
  { key: "block", label: "Block", dotBg: "bg-[#f59e0b]", activeBg: "bg-[#b45309]" },
];

export default function SuccessStoriesTab({
  stories,
  onDeleteStory,
  session,
}) {
  const [levelFilter, setLevelFilter] = useState("all");

  const filteredStories = useMemo(() => {
    let list = stories;
    if (levelFilter !== "all") {
      list = list.filter((s) => s.level?.toLowerCase() === levelFilter.toLowerCase());
    }
    return list;
  }, [stories, levelFilter]);

  return (
    <div className="block animate-fadeIn">
      {/* Header controls: Level filter + Add Story button matching prototype .ss-head-row */}
      <div className="flex items-center justify-between gap-3 mb-3.5 flex-wrap">
        {/* Filter Pills with Tailwind */}
        <div
          className="flex flex-wrap gap-1 bg-white p-1 rounded-full border border-[#efe9e5] shadow-xs w-fit"
          role="tablist"
          aria-label="Filter success stories by administrative level"
        >
          {LEVELS.map((lvl) => {
            const isActive = levelFilter === lvl.key;
            return (
              <button
                key={lvl.key}
                type="button"
                role="tab"
                aria-selected={isActive}
                className={`px-3.5 py-1.5 rounded-full text-xs font-bold tracking-wide transition-all inline-flex items-center gap-1.5 cursor-pointer border-0 ${
                  isActive
                    ? `${lvl.activeBg} !text-white shadow-xs`
                    : "text-slate-500 hover:text-slate-900 hover:bg-slate-50"
                }`}
                onClick={() => setLevelFilter(lvl.key)}
              >
                <span
                  className={`w-2 h-2 rounded-full shrink-0 ${
                    isActive ? "bg-white" : lvl.dotBg
                  }`}
                  aria-hidden="true"
                />
                <span className={isActive ? "!text-white font-bold" : ""}>
                  {lvl.label}
                </span>
              </button>
            );
          })}
        </div>
      </div>

      {/* Stories Grid with Tailwind */}
      {filteredStories.length === 0 ? (
        <div className="p-12 text-center text-slate-500 bg-white border border-dashed border-[#e2dad5] rounded-2xl my-5">
          <div className="text-3xl mb-2">📖</div>
          <b className="text-slate-900 block text-base font-bold">
            No success stories found
          </b>
          <span className="text-xs md:text-sm text-slate-500 mt-1 block">
            No stories currently available for this administrative level.
          </span>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-3.5">
          {filteredStories.map((story) => (
            <article
              key={story.id || story.title}
              className="bg-white border border-[#e2dad5] hover:border-slate-300 rounded-2xl shadow-xs hover:shadow-md transition-all hover:-translate-y-0.5 overflow-hidden flex flex-col"
            >
              {/* Cover with overlay and badge (matching prototype .story-cover) */}
              <div
                className="h-[150px] bg-cover bg-top relative bg-slate-700"
                style={{
                  backgroundImage: `url('${story.cover}')`,
                  backgroundPosition: story.pos || "top center",
                }}
              >
                <div
                  className="absolute inset-0 pointer-events-none"
                  style={{
                    background:
                      "linear-gradient(180deg, transparent 40%, rgba(11,18,32,0.5) 100%)",
                  }}
                />

                <span className="absolute left-3 top-3 px-2.5 py-1 rounded-full text-[10px] font-extrabold tracking-wider uppercase bg-white text-[#1f2a44] shadow-xs z-10">
                  {story.level}
                </span>

                <span className="absolute left-3 bottom-2 text-white text-xs font-semibold z-10 drop-shadow-sm truncate max-w-[90%]">
                  {story.loc}
                </span>
              </div>

              {/* Story Body */}
              <div className="p-4 md:p-4.5 flex-1 flex flex-col">
                <h3 className="text-sm md:text-[15px] font-bold text-slate-900 leading-snug mb-1.5">
                  {story.title}
                </h3>
                <p className="text-xs md:text-[13px] text-slate-600 leading-relaxed flex-1 m-0">
                  {story.desc}
                </p>

                {story.metrics && (
                  <div className="grid grid-cols-3 gap-1.5 mt-2.5">
                    {story.metrics.map((m, idx) => (
                      <div
                        key={idx}
                        className="bg-slate-50 border border-[#efe9e5] rounded-sm p-1.5 text-left"
                      >
                        <div className="text-sm font-extrabold text-[#0f766e] leading-none tabular-nums">
                          {m.n}
                        </div>
                        <div
                          className="text-[9.5px] uppercase tracking-wide text-slate-500 font-bold mt-1 truncate"
                          title={m.l}
                        >
                          {m.l}
                        </div>
                      </div>
                    ))}
                  </div>
                )}

                {story.attachments && story.attachments.length > 0 && (
                  <div className="mt-2.5 pt-2 border-t border-[#efe9e5]">
                    <AttachmentViewer attachments={story.attachments} compact={false} />
                  </div>
                )}

                <div className="flex justify-between items-center pt-2 mt-2.5 border-t border-[#efe9e5] text-xs text-slate-500">
                  <span className="truncate max-w-[65%]">
                    Contributed by <b className="text-slate-800 font-semibold">{story.by}</b>
                  </span>
                  <span className="shrink-0">{story.date}</span>
                </div>
              </div>
            </article>
          ))}
        </div>
      )}

    </div>
  );
}
