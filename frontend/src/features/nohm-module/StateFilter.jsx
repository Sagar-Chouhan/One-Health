import { useOutletContext } from "react-router-dom";

export default function StateFilter({ actions }) {
  const filter = useOutletContext()?.stateFilter;
  if (!filter) return null;
  return <form className="district-toolbar" onSubmit={(event) => { event.preventDefault(); filter.onSearch(); }}>
    <label>State<select aria-label="State" value={filter.value} onChange={(event) => filter.onChange(event.target.value)} disabled={filter.loading}>
      <option value="">All states / UTs</option>
      {filter.states.map((state) => <option key={state.state_lgd_code} value={state.state_lgd_code}>{state.state_name}</option>)}
    </select></label>
    <label>District<select aria-label="District" value={filter.districtValue} onChange={(event) => filter.onDistrictChange(event.target.value)} disabled={!filter.value || filter.districtLoading || Boolean(filter.districtError)}>
      <option value="">{!filter.value ? "Select a state first" : "All districts"}</option>
      {filter.districts.map((district) => <option key={district.district_lgd_code} value={district.district_lgd_code}>{district.district_name}</option>)}
    </select></label>
    <button type="submit" className="district-primary nohm-filter-button" disabled={filter.loading || Boolean(filter.error) || (Boolean(filter.value) && (filter.districtLoading || Boolean(filter.districtError)))}>Search</button>
    <button type="button" className="fbtn nohm-filter-button" disabled={!filter.canReset} onClick={filter.onReset}>Reset</button>
    {actions && <div className="nohm-export-actions">{actions}</div>}
    {filter.loading && <span role="status">Loading states…</span>}
    {filter.error && <><span role="alert">Unable to load state filters.</span><button type="button" className="fbtn" onClick={filter.retry}>Retry</button></>}
    {filter.value && filter.districtLoading && <span role="status">Loading districts…</span>}
    {filter.value && filter.districtError && <><span role="alert">Unable to load districts.</span><button type="button" className="fbtn" onClick={filter.retryDistricts}>Retry districts</button></>}
  </form>;
}
