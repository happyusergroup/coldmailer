import { Outlet, Link } from "react-router-dom";

export default function MainLayout() {
  return (
    <div style={{ display: "flex", minHeight: "100vh" }}>
      <aside
        style={{
          width: 220,
          background: "#20232a",
          color: "#fff",
          padding: 20,
        }}
      >
        <h2>ColdMailer</h2>

        <nav
          style={{
            display: "flex",
            flexDirection: "column",
            gap: 12,
            marginTop: 20,
          }}
        >
          <Link to="/">Dashboard</Link>
          <Link to="/smtp">SMTP</Link>
          <Link to="/campaigns">Campaigns</Link>
          <Link to="/users">Users</Link>
        </nav>
      </aside>

      <main
        style={{
          flex: 1,
          padding: 30,
          background: "#f5f5f5",
        }}
      >
        <Outlet />
      </main>
    </div>
  );
}
