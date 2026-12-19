import { api } from "../../store/api.js";

// Map and graph need the full district, while tables use server pagination.
// Fetch pages in bounded batches and let RTK Query cache/abort the complete result.
export const districtApi = api.injectEndpoints({
  endpoints: (builder) => ({
    districtTeam: builder.query({
      async queryFn(params = {}, _queryApi, _extraOptions, baseQuery) {
        const requestPage = (page) => baseQuery({
          path: "/api/district/me/volunteers", params: { ...params, page, page_size: 100 }, auth: true,
        });
        const first = await requestPage(1);
        if (first.error) return { error: first.error };
        const data = [...first.data.data];
        const pages = Math.ceil(first.data.total / 100);
        for (let page = 2; page <= pages; page += 4) {
          if (_queryApi.signal.aborted) return { error: { status: "FETCH_ERROR", message: "Request cancelled." } };
          const results = await Promise.all(Array.from({ length: Math.min(4, pages - page + 1) }, (_, i) => requestPage(page + i)));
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

export const { useDistrictTeamQuery } = districtApi;

export function districtProfile(profile) {
  if (!profile) return null;
  return {
    name: profile.account_name, title: "District Nodal Officer", roleLabel: "District Nodal Officer",
    district: profile.district_name, state: profile.state_name, pillarLabel: "All departments", block: "",
  };
}

export function supervisorChartRows(rows = []) {
  return rows.map((row) => ({ ...row, id: row.supervisor_id, name: row.supervisor_name, pillarLabel: row.department_name || "" }));
}
