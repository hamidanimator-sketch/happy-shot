const STATS = [
  { value: "9", label: "Product flavors" },
  { value: "—", label: "Distribution partners" },
  { value: "—", label: "Markets served" },
  { value: "—", label: "Years of experience" },
];

export default function Stats() {
  return (
    <section className="section--forest" style={{ paddingBlock: "clamp(2.5rem, 5vw, 4rem)" }}>
      <div className="container">
        <div className="stats__head">
          <div>
            <span className="eyebrow" style={{ color: "var(--gold)" }}>By the numbers</span>
            <h2 className="display h2" style={{ color: "var(--ivory)", marginTop: "0.6rem" }}>
              Built for a broader table.
            </h2>
          </div>
          <p className="lede" style={{ color: "rgba(252,249,242,0.6)", maxWidth: "24rem" }}>
            Editable placeholders — we publish these figures only once our partners confirm them.
          </p>
        </div>

        <div className="stats" style={{ marginTop: "clamp(1.8rem, 3vw, 2.8rem)" }}>
          {STATS.map((stat) => (
            <div key={stat.label}>
              <p className="stat__value">{stat.value}</p>
              <p className="stat__label">{stat.label}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
