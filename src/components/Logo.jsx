import React from "react";

export default function Logo({ light = false, compact = false }) {
  return (
    <span className="brand" aria-label="Happy Shot">
      <span
        className="brand__mark"
        style={light ? { background: "rgba(252,249,242,0.12)", color: "var(--gold)" } : undefined}
        aria-hidden="true"
      >
        HS
      </span>
      <span>
        <span className="brand__name" style={light ? { color: "var(--ivory)" } : undefined}>
          Happy Shot
        </span>
        {!compact && (
          <span className="brand__sub" style={light ? { color: "rgba(252,249,242,0.55)" } : undefined}>
            Fermented Botanicals
          </span>
        )}
      </span>
    </span>
  );
}
