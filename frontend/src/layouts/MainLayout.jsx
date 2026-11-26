import React from "react";
import Header from "../components/Header";
import Footer from "../components/Footer";

export default function MainLayout({ backendStatus, children }) {
  return (
    <div className="dn-shell">
      <Header backendStatus={backendStatus} />
      <main className="dn-main">{children}</main>
      <Footer />
    </div>
  );
}
