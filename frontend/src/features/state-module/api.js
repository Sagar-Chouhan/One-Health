import { api } from "../../store/api.js";
import { useOutletContext } from "react-router-dom";

export function usePortal() {
  const account = useOutletContext();
  const mode = account?.portalMode || "state";
  return {
    account, mode, prefix: mode,
    apiBase: `/api/${mode}/me`,
    scope: mode === "nohm" ? {
      ...(account.state_lgd_code ? { state_lgd_code: account.state_lgd_code } : {}),
      ...(account.district_lgd_code ? { district_lgd_code: account.district_lgd_code } : {}),
    } : {},
    area: mode === "nohm" ? [account.district_name, account.state_name].filter(Boolean).join(", ") : "your state",
  };
}

export const stateApi = api.injectEndpoints({
  endpoints: (builder) => ({
    stateTeam: builder.query({
      async queryFn({ portalMode = "state", ...params } = {}, _queryApi, _extraOptions, baseQuery) {
        const requestPage = (page) => baseQuery({
          path: `/api/${portalMode}/me/volunteers`, params: { ...params, page, page_size: 100 }, auth: true,
        });
        const first = await requestPage(1);
        if (first.error) return { error: first.error };
        const data = [...first.data.data];
        const pages = Math.ceil(first.data.total / 100);
        for (let page = 2; page <= pages; page += 4) {
          if (_queryApi.signal.aborted) return { error: { status: "FETCH_ERROR", message: "Request cancelled." } };
          const results = await Promise.all(Array.from({ length: Math.min(4, pages - page + 1) }, (_, index) => requestPage(page + index)));
          const failure = results.find((result) => result.error);
          if (failure) return { error: failure.error };
          results.forEach((result) => data.push(...result.data.data));
        }
        return { data };
      },
      providesTags: ["Team"],
    }),
  }),
});

export const { useStateTeamQuery } = stateApi;

export function stateProfile(profile) {
  if (!profile) return null;
  return {
    name: profile.account_name,
    title: profile.portalMode === "nohm" ? "NOHM / NCDC" : "State Nodal Officer",
    roleLabel: profile.portalMode === "nohm" ? "NOHM / NCDC" : "State Nodal Officer",
    national: profile.portalMode === "nohm" && !profile.state_lgd_code,
    state: profile.state_name,
    district: profile.district_name || "",
    block: "",
    pillarLabel: "All departments",
  };
}

export function supervisorChartRows(rows = []) {
  return rows.map((row) => ({ ...row, id: row.supervisor_id, name: row.supervisor_name, pillarLabel: row.department_name || "" }));
}
