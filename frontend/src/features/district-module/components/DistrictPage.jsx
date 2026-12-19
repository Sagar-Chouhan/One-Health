import { Link, useOutletContext } from "react-router-dom";
import { ShellTop, ShellBottom } from "../../../shell/Shell.jsx";
import { Icon } from "../../../lib/icons.jsx";

export default function DistrictPage({ title, active, children, actions }) {
  const profile = useOutletContext();
  return <>
    <ShellTop mode="district" active={active} />
    <section className="band district-band">
      <div className="district-wrap">
        <ol className="crumb" aria-label="Breadcrumb">
          <li><Link to="/district-dashboard" aria-label="District dashboard"><Icon name="home" /></Link></li>
          <li aria-hidden="true"><Icon name="chev" /></li><li aria-current="page">{title}</li>
        </ol>
        <div className="district-heading"><h1>{title}</h1>{actions}</div>
        <p className="district-scope"><Icon name="info" /><span><b>{profile?.account_name}</b> · District Nodal Officer · <b>{profile?.district_name}, {profile?.state_name}</b> · All departments</span></p>
      </div>
    </section>
    <main id="main" className="district-wrap district-content">{children}</main>
    <ShellBottom mode="district" />
  </>;
}
