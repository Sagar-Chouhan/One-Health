import React, { useState, useMemo } from "react";
import { useOutletContext, useSearchParams } from "react-router-dom";
import { ShellTop, ShellBottom } from "@/shell/Shell.jsx";
import { useToast } from "@/shell/ToastContext.jsx";
import { useSelector } from "react-redux";
import { selectSession } from "@/store/authSlice.js";
import { useApiQuery } from "@/store/api.js";
import { normalizeStories, readStoredStories } from "@/features/cohv-module/Resource/services/resource.transforms.js";
import { resourceService } from "@/features/cohv-module/Resource/services/resource.service.js";

import PublicAdvisoriesTab from "@/features/cohv-module/Resource/components/PublicAdvisoriesTab.jsx";
import FieldMaterialsTab from "@/features/cohv-module/Resource/components/FieldMaterialsTab.jsx";
import SuccessStoriesTab from "@/features/cohv-module/Resource/components/SuccessStoriesTab.jsx";
import StateFilter from "@/features/nohm-module/StateFilter.jsx";

const MAIN_TABS = [
  { key: "advisories", label: "Public advisories" },
  { key: "materials", label: "Field materials" },
  { key: "stories", label: "Success stories" },
];

export default function ResourcePage({ district = false, state = false, nohm = false }) {
  const account = useOutletContext();
  const [searchParams, setSearchParams] = useSearchParams();
  const toast = useToast();
  const session = useSelector(selectSession);

  // Read initial tab from URL (?tab=materials|stories|advisories)
  const tabParam = searchParams.get("tab");
  const activeTab = ["advisories", "materials", "stories"].includes(tabParam) ? tabParam : "advisories";

  // Sync tab with URL
  const handleTabChange = (key) => {
    setSearchParams({ tab: key });
  };

  // Dynamic state for field materials and stories
  const [materials, setMaterials] = useState(() => resourceService.getMaterials());
  const [localStories, setLocalStories] = useState(readStoredStories);
  const storyPage = Math.max(1, Number(searchParams.get("page")) || 1);
  const scopedPortal = district || state || nohm;
  const mode = nohm ? "nohm" : state ? "state" : district ? "district" : "supervisor";
  const storiesPath = scopedPortal ? `/api/${mode}/me/stories` : "/api/success-stories/all";
  const storiesQuery = useApiQuery(storiesPath, scopedPortal ? {
    page: storyPage, page_size: 12,
    ...(nohm && account?.state_lgd_code ? { state_lgd_code: account.state_lgd_code } : {}),
    ...(nohm && account?.district_lgd_code ? { district_lgd_code: account.district_lgd_code } : {}),
  } : {}, { auth: scopedPortal, skip: activeTab !== "stories" });
  const stories = useMemo(() => [...(scopedPortal ? [] : localStories), ...normalizeStories(storiesQuery.data)], [scopedPortal, localStories, storiesQuery.data]);

  const handleAddResource = (newResource) => {
    const updated = resourceService.addMaterial(newResource);
    setMaterials(updated);
    toast(`Added resource: "${newResource.title}"`);
  };

  const handleDeleteResource = (id) => {
    const updated = resourceService.deleteMaterial(id);
    setMaterials(updated);
    toast("Resource removed successfully");
  };

  const handleAddStory = async (newStory) => {
    await resourceService.addStory(newStory);
    setLocalStories(readStoredStories());
    toast(`Success story published: "${newStory.title}"`);
  };

  const handleDeleteStory = async (storyId) => {
    resourceService.deleteStory(storyId);
    setLocalStories(readStoredStories());
    toast("Success story deleted");
  };

  return (
    <>
      <ShellTop mode={mode} active="resources" />

      {/* Main Shell matching prototype .r-shell */}
      <main id="main" className="w-full min-h-[calc(100vh-140px)] bg-[#f7f3f0] py-3.5 px-4 md:px-8">
        <div className="max-w-7xl mx-auto">
          {nohm && <StateFilter />}
          {/* Top Pill Toggle — Three sections */}
          <div
            className="flex gap-1.5 bg-white p-1.5 rounded-full border border-[#e2dad5] shadow-xs w-fit mb-3.5"
            role="tablist"
            aria-label="Resource sections"
          >
            {MAIN_TABS.map((tab) => {
              const isActive = activeTab === tab.key;
              return (
                <button
                  key={tab.key}
                  type="button"
                  role="tab"
                  aria-selected={isActive}
                  className={`px-4 py-1.5 rounded-full text-xs font-bold tracking-wide uppercase transition-all cursor-pointer border-0 ${
                    isActive
                      ? "bg-[#1f2a44] !text-white shadow-xs"
                      : "text-slate-500 hover:text-[#1f2a44] hover:bg-slate-50"
                  }`}
                  data-tab={tab.key}
                  onClick={() => handleTabChange(tab.key)}
                >
                  <span className={isActive ? "!text-white font-bold" : ""}>
                    {tab.label}
                  </span>
                </button>
              );
            })}
          </div>

          {/* Tab 1: Public Advisories */}
          {activeTab === "advisories" && <PublicAdvisoriesTab />}

          {/* Tab 2: Field Materials */}
          {activeTab === "materials" && (
            <FieldMaterialsTab
              resources={materials}
              onAddResource={handleAddResource}
              onDeleteResource={handleDeleteResource}
              isAdmin={false}
            />
          )}

          {/* Tab 3: Success Stories */}
          {activeTab === "stories" && (
            <>
            {storiesQuery.isLoading ? <p role="status">Loading success stories…</p> : storiesQuery.error ? <p role="alert">{storiesQuery.error.message || "Could not load stories."}</p> :
            <SuccessStoriesTab
              stories={stories}
              onAddStory={handleAddStory}
              onDeleteStory={handleDeleteStory}
              session={session}
            />}
            {scopedPortal && storiesQuery.data?.total > 12 && <div className="district-pagination"><button className="fbtn" disabled={storyPage <= 1 || storiesQuery.isFetching} onClick={() => setSearchParams({ tab: "stories", page: String(storyPage - 1) })}>Previous</button><span>Page {storyPage} of {Math.ceil(storiesQuery.data.total / 12)}</span><button className="fbtn" disabled={storyPage * 12 >= storiesQuery.data.total || storiesQuery.isFetching} onClick={() => setSearchParams({ tab: "stories", page: String(storyPage + 1) })}>Next</button></div>}
            </>
          )}
        </div>
      </main>

      <ShellBottom mode={mode} />
    </>
  );
}
