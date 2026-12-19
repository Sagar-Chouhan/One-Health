import { Link, useOutletContext } from "react-router-dom";
import { ShellTop, ShellBottom } from "../../../shell/Shell.jsx";
import { Icon } from "../../../lib/icons.jsx";
import StateFilter from "../../nohm-module/StateFilter.jsx";

export default function DistrictPage({ title, active, children, actions, filterActions, mode = "district" }) {
  const profile = useOutletContext();
  const statePortal = mode === "state";
  const nohmPortal = mode === "nohm";
  const home = nohmPortal ? "/nohm-dashboard" : statePortal ? "/state-dashboard" : "/district-dashboard";
  const roleLabel = nohmPortal ? "NOHM / NCDC" : statePortal ? "State Nodal Officer" : "District Nodal Officer";
  const scopeLabel = statePortal
    ? profile?.state_name
    : [profile?.district_name, profile?.state_name].filter(Boolean).join(", ");
  return <>
    <ShellTop mode={mode} active={active} />
    <section className="band district-band">
      <div className="district-wrap">
        <ol className="crumb" aria-label="Breadcrumb">
          <li><Link to={home} aria-label={`${roleLabel} dashboard`}><Icon name="home" /></Link></li>
          <li aria-hidden="true"><Icon name="chev" /></li><li aria-current="page">{title}</li>
        </ol>
        <div className="district-heading"><h1>{title}</h1>{actions}</div>
        <p className="district-scope"><Icon name="info" /><span><b>{profile?.account_name}</b> · {roleLabel} · <b>{scopeLabel}</b> · All departments</span></p>
      </div>
    </section>
    <main id="main" className="district-wrap district-content">{nohmPortal && <StateFilter actions={filterActions} />}{children}</main>
    <ShellBottom mode={mode} />
  </>;
}
