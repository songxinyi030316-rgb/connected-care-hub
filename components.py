from __future__ import annotations

from html import escape

import pandas as pd
import streamlit as st


def html(content: str) -> None:
    st.html(content)


def badge(label: str, kind: str = "gray") -> str:
    return f'<span class="badge badge-{kind}">{escape(str(label))}</span>'


def risk_kind(risk: str) -> str:
    return {"Critical": "red", "High": "red", "Medium": "amber", "Low": "green"}.get(str(risk), "gray")


def status_kind(status: str) -> str:
    text = str(status).lower()
    if "critical" in text or "overdue" in text:
        return "red"
    if "delayed" in text or "pending" in text or "waitlist" in text or "needed" in text or "limited" in text:
        return "amber"
    if "active" in text or "completed" in text or "available" in text or "confirmed" in text:
        return "green"
    if "progress" in text or "booked" in text or "submitted" in text or "review" in text:
        return "blue"
    return "gray"


def segment_kind(segment: str) -> str:
    return {"3A": "blue", "3AB": "blue", "3AC": "blue", "Palliative": "teal"}.get(str(segment), "gray")


def display_date(value: pd.Timestamp | str) -> str:
    ts = pd.to_datetime(value)
    return f"{ts.strftime('%B')} {ts.day}, {ts.year}"


def short_date(value: pd.Timestamp | str) -> str:
    return pd.to_datetime(value).strftime("%Y-%m-%d")


def section_header(title: str, helper: str = "") -> None:
    st.html(f'<h1 class="page-title">{escape(title)}</h1>')
    if helper:
        st.html(f'<p class="section-copy">{escape(helper)}</p>')


def metric_card(label: str, value: int | str, note: str = "") -> None:
    html(
        f"""
        <div class="metric-card">
            <div class="metric-label">{escape(str(label))}</div>
            <div class="metric-value">{escape(str(value))}</div>
            <div class="metric-note">{escape(str(note))}</div>
        </div>
        """
    )


def content_card(title: str, body: str, badges: str = "") -> None:
    html(
        f"""
        <div class="content-card">
            <h3>{escape(title)}</h3>
            <p>{badges}</p>
            <p>{body}</p>
        </div>
        """
    )


def privacy_panel(compact: bool = False) -> None:
    items = [
        "Existing systems remain the source of truth.",
        "The hub does not store full medical records.",
        "Only minimum necessary coordination data is displayed.",
        "Access is role-based and consent-aware.",
        "Every view and update is captured in an audit trail.",
    ]
    if compact:
        items = items[:3] + ["Role-based access, consent controls, and audit logging govern use."]
    bullets = "".join(f"<li>{escape(item)}</li>" for item in items)
    html(f'<div class="privacy-panel"><h3>Privacy and governance by design</h3><ul>{bullets}</ul></div>')


def timeline_icon(event_type: str) -> str:
    mapping = {
        "Referral": "R",
        "Assessment": "A",
        "Coordination": "C",
        "Appointment": "V",
        "Follow-up": "F",
        "Service": "S",
        "Gap": "G",
        "Delay": "D",
        "Barrier": "B",
    }
    return mapping.get(str(event_type), "N")


def render_timeline(events: pd.DataFrame) -> None:
    if events.empty:
        st.info("No journey events are available in this mock view.")
        return
    rows = []
    for _, event in events.sort_values("event_date").iterrows():
        owner = event.get("owner", "")
        next_step = event.get("next_step", "")
        ownership = ""
        if owner or next_step:
            ownership = f"""
                    <div class="timeline-ownership">
                        <span><strong>Owner:</strong> {escape(str(owner))}</span>
                        <span><strong>Next step:</strong> {escape(str(next_step))}</span>
                    </div>
            """
        rows.append(
            f"""
            <div class="timeline-row">
                <div class="timeline-icon">{escape(timeline_icon(event['event_type']))}</div>
                <div>
                    <div class="timeline-meta">{escape(display_date(event['event_date']))} | {escape(event['source_system'])}</div>
                    <div class="timeline-title">{escape(event['event_title'])}</div>
                    <div class="timeline-detail">{escape(event['event_detail'])}</div>
                    {ownership}
                </div>
            </div>
            """
        )
    html(f'<div class="timeline">{"".join(rows)}</div>')
