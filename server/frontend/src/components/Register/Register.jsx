import React, { useState } from "react";

const initialForm = { username: "", first_name: "", last_name: "", email: "", password: "" };

export default function Register() {
  const [form, setForm] = useState(initialForm);
  const [message, setMessage] = useState("");
  const update = (event) => setForm({ ...form, [event.target.name]: event.target.value });

  async function submit(event) {
    event.preventDefault();
    setMessage("Use the Django registration page at /register/ to create your account.");
  }

  return (
    <main className="register-page">
      <section className="register-card">
        <p className="eyebrow">JOIN BEST CARS</p>
        <h1>Create your account</h1>
        <p>Register to share dealership reviews and help other drivers.</p>
        <form onSubmit={submit}>
          <label>Username<input name="username" value={form.username} onChange={update} autoComplete="username" required /></label>
          <label>First Name<input name="first_name" value={form.first_name} onChange={update} required /></label>
          <label>Last Name<input name="last_name" value={form.last_name} onChange={update} required /></label>
          <label>Email<input name="email" type="email" value={form.email} onChange={update} autoComplete="email" required /></label>
          <label>Password<input name="password" type="password" value={form.password} onChange={update} autoComplete="new-password" required /></label>
          <button type="submit">Register</button>
        </form>
        {message && <p role="status">{message}</p>}
      </section>
    </main>
  );
}
