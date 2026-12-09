import { useState } from "react";
import { ArrowRight, Check } from "./icons.jsx";

const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i;
const EMPTY = { name: "", email: "", company: "", market: "", message: "" };

export default function InquiryForm({ kind = "contact", dark = false }) {
  const isPartner = kind === "distributor";
  const [values, setValues] = useState(EMPTY);
  const [errors, setErrors] = useState({});
  const [status, setStatus] = useState("idle");

  const change = (field) => (event) => {
    const { value } = event.target;
    setValues((prev) => ({ ...prev, [field]: value }));
    setErrors((prev) => ({ ...prev, [field]: undefined }));
  };

  const validate = () => {
    const next = {};
    if (!values.name.trim()) next.name = "Please tell us your name.";
    if (!values.email.trim()) next.email = "We need an email to reply.";
    else if (!EMAIL_RE.test(values.email.trim())) next.email = "That email doesn't look right.";
    if (isPartner && !values.company.trim()) next.company = "Company or brand name is required.";
    if (isPartner && !values.market.trim()) next.market = "Tell us which market you cover.";
    if (!values.message.trim()) next.message = "Add a short note so we can help.";
    return next;
  };

  const onSubmit = async (event) => {
    event.preventDefault();
    const next = validate();
    setErrors(next);
    if (Object.keys(next).length > 0) return;

    setStatus("sending");
    try {
      const response = await fetch("/api/inquiries", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ kind, ...values }),
      });
      if (!response.ok) throw new Error("request failed");
      setStatus("sent");
      setValues(EMPTY);
    } catch {
      setStatus("error");
    }
  };

  return (
    <form className={`form ${dark ? "form--dark" : ""}`} onSubmit={onSubmit} noValidate>
      <div className="form__row">
        <Field label="Full name" id="name" value={values.name} onChange={change("name")} error={errors.name} />
        <Field label="Email" id="email" type="email" value={values.email} onChange={change("email")} error={errors.email} />
      </div>

      {isPartner && (
        <div className="form__row">
          <Field id="company" label="Company" value={values.company} onChange={change("company")} error={errors.company} />
          <Field id="market" label="Market / region" value={values.market} onChange={change("market")} error={errors.market} />
        </div>
      )}

      <Field
        id="message"
        label={isPartner ? "Tell us about your business" : "How can we help?"}
        textarea
        value={values.message}
        onChange={change("message")}
        error={errors.message}
      />

      <div className="form__actions">
        <button type="submit" className="btn" disabled={status === "sending"}>
          {status === "sending" ? "Sending…" : isPartner ? "Send partnership inquiry" : "Send message"}
          {status !== "sending" && <ArrowRight size={15} />}
        </button>
        {status === "sent" && (
          <p className="form__status form__status--ok">
            <Check size={14} /> Thank you — your message is with our team.
          </p>
        )}
        {status === "error" && (
          <p className="form__status form__status--err">Something went wrong. Please try again, or email us directly.</p>
        )}
      </div>
    </form>
  );
}

function Field({ id, label, type = "text", value, onChange, error, textarea = false }) {
  return (
    <div className={`field ${error ? "field--invalid" : ""}`}>
      <label className="field__label" htmlFor={id}>
        {label}
      </label>
      {textarea ? (
        <textarea id={id} className="field__control" rows={4} value={value} onChange={onChange} aria-invalid={Boolean(error)} />
      ) : (
        <input id={id} className="field__control" type={type} value={value} onChange={onChange} aria-invalid={Boolean(error)} />
      )}
      {error && <span className="field__error">{error}</span>}
    </div>
  );
}
