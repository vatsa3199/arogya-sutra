"use strict";

const test = require("node:test");
const assert = require("node:assert/strict");
const booking = require("../assets/js/booking-model.js");

const TODAY = "2026-12-30"; // a Wednesday
const CLOSED = [0];
const valid = { name: "Asha", phone: "9876543210" };

test("accepts a minimal valid request", () => {
  assert.deepEqual(booking.validate(valid, TODAY), {});
});

test("requires a name and a 10-digit phone", () => {
  const errors = booking.validate({ name: "  ", phone: "12345" }, TODAY);
  assert.deepEqual(Object.keys(errors).sort(), ["name", "phone"]);
});

test("accepts +91 and spaces, rejects non-digits", () => {
  assert.equal(booking.normalisePhone("+91 98765 43210"), "9876543210");
  assert.ok(booking.validate({ ...valid, phone: "1e99999999" }, TODAY).phone);
});

test("rejects past dates, Sundays and odd ages or emails", () => {
  assert.ok(booking.validate({ ...valid, date: "2026-12-29" }, TODAY).date);
  assert.ok(booking.validate({ ...valid, date: "2027-01-03" }, TODAY, CLOSED).date);
  assert.ok(booking.validate({ ...valid, age: "200" }, TODAY).age);
  assert.ok(booking.validate({ ...valid, email: "a@b" }, TODAY).email);
});

test("formats today from local time, not UTC", () => {
  assert.equal(booking.isoDate(new Date(2027, 0, 5, 0, 30)), "2027-01-05");
});

test("message carries every field and is safely encoded", () => {
  const url = booking.whatsappUrl("911234567890", {
    ...valid, age: "30", email: "a@b.co", concern: "sleep & stress #1",
  });
  const parsed = new URL(url);
  assert.equal(parsed.origin, "https://wa.me");
  const text = parsed.searchParams.get("text");
  for (const part of ["Asha", "9876543210", "30", "a@b.co", "stress #1"]) {
    assert.ok(text.includes(part), part);
  }
});

test("closed days come from the caller", () => {
  const sunday = { ...valid, date: "2027-01-03" };
  assert.deepEqual(booking.validate(sunday, TODAY, []), {});
  assert.equal(
    booking.validate({ ...valid, date: "2027-01-04" }, TODAY, [1]).date,
    "We are closed on Mondays.",
  );
});
