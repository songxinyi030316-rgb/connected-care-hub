from __future__ import annotations

import base64
from html import escape
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

from components import (
    badge,
    content_card,
    display_date,
    html,
    metric_card,
    privacy_panel,
    render_timeline,
    risk_kind,
    section_header,
    segment_kind,
    short_date,
    status_kind,
)
from data import USERS, load_data
from styles import inject_css


APP_TITLE = "Connected Care Hub"
APP_SUBTITLE = "A coordination layer for advanced and palliative care navigation"
DASHBOARD_HERO_PATH = Path(__file__).parent / "assets" / "hero" / "connected_care_hero.png"
LOGIN_HERO_PATH = Path(__file__).parent / "assets" / "hero" / "login.png"
HEALTHCARE_LOGIN_HERO_PATH = Path(__file__).parent / "assets" / "hero" / "healthcare_login.png"
PATIENT_LOGIN_HERO_PATH = Path(__file__).parent / "assets" / "hero" / "patientlogin.png"
PATIENT_DASHBOARD_HERO_PATH = Path(__file__).parent / "assets" / "hero" / "patientdashboard.png"

ROLE_PAGES = {
    "Patient / Caregiver": [
        "My Care Journey",
        "My Information",
        "My Appointments",
        "My Referrals",
        "My Care Team",
        "Services & Navigation",
        "Contact my Coordinator",
    ],
    "Care Coordinator": [
        "Overview Dashboard",
        "Patient Registry",
        "Patient Detail Page",
        "Coordination Tasks",
        "Service Navigation",
        "AI Coordination Assistant",
    ],
    "Clinician / Specialist": [
        "Patient Registry",
        "Patient Detail Page",
        "Patient Journey Timeline",
        "Referral Status",
        "Care Plan Snapshot",
    ],
    "Community Provider": [
        "Assigned Patients",
        "Service Navigation",
        "Referral Updates",
        "Patient Journey Snapshot",
    ],
    "System Admin": [
        "Full Overview Dashboard",
        "Population Segmentation",
        "Interoperability / Privacy",
        "Audit Log",
        "System Configuration",
    ],
}

WORKFORCE_ROLES = [
    "Care Coordinator",
    "Clinician / Specialist",
    "Community Provider",
    "System Admin",
]


st.set_page_config(page_title=APP_TITLE, layout="wide", initial_sidebar_state="expanded")
inject_css()


@st.cache_data
def cached_data() -> dict[str, pd.DataFrame]:
    return load_data()


def init_state() -> None:
    defaults = {
        "authenticated": False,
        "user": None,
        "entry_mode": "landing",
        "updates": [],
        "selected_patient_id": None,
        "nav_page": None,
        "pending_nav_page": None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value
    if "patients_state" not in st.session_state:
        st.session_state.patients_state = cached_data()["patients"].copy()
    elif "coordination_id" not in st.session_state.patients_state.columns:
        st.session_state.patients_state = cached_data()["patients"].copy()
    if "tasks_state" not in st.session_state:
        st.session_state.tasks_state = cached_data()["tasks"].copy()
    elif "coordination_id" not in st.session_state.tasks_state.columns:
        st.session_state.tasks_state = cached_data()["tasks"].copy()
    if "audit_logs_state" not in st.session_state:
        st.session_state.audit_logs_state = cached_data()["audit_logs"].copy()
    elif "coordination_id" not in st.session_state.audit_logs_state.columns:
        st.session_state.audit_logs_state = cached_data()["audit_logs"].copy()
    if "services_state" not in st.session_state:
        st.session_state.services_state = cached_data()["services"].copy()


init_state()
DATA = cached_data()


def image_data_uri(path: Path) -> str:
    if not path.exists():
        return ""
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{encoded}"


def demo_credentials(mode: str) -> str:
    roles = ["Patient / Caregiver"] if mode == "patient" else ["Care Coordinator"]
    lines = [f"{u['role']}: {u['email']} / demo123" for u in USERS if u["role"] in roles]
    return "<br>".join(escape(line.replace("Care Coordinator", "Care Manager / Navigator")) for line in lines)


def landing_page() -> None:
    src = image_data_uri(LOGIN_HERO_PATH)
    image = f'<img src="{src}" alt="Connected Care Hub access portals">' if src else ""
    html(
        f"""
        <div class="landing-wrap">
            <div class="login-hero-image">
                {image}
            </div>
            <div class="portal-section-heading">
                <h2>Choose Your Access Portal</h2>
                <p>Select the portal that matches your role.</p>
            </div>
        </div>
        """
    )
    left, right = st.columns(2, gap="large")
    with left:
        html(
            """
            <div class="portal-card">
                <div class="portal-icon patient-icon" aria-hidden="true">
                    <span>PF</span>
                </div>
                <h2>Patient & Caregiver Portal</h2>
                <p>For patients, family members, and caregivers.</p>
                <ul class="portal-features">
                    <li>View care journey</li>
                    <li>View appointments</li>
                    <li>Track referrals</li>
                    <li>Contact care manager</li>
                    <li>Find services</li>
                </ul>
            </div>
            """
        )
        if st.button("Access Patient Portal", type="primary", width="stretch"):
            st.session_state.entry_mode = "patient"
            st.rerun()
    with right:
        html(
            """
            <div class="portal-card">
                <div class="portal-icon workforce-icon" aria-hidden="true">
                    <span>HC</span>
                </div>
                <h2>Healthcare Workforce Portal</h2>
                <p>For care managers, navigators, clinicians, specialists, community providers, and system administrators.</p>
                <ul class="portal-features">
                    <li>Care coordination</li>
                    <li>Population management</li>
                    <li>Referral tracking</li>
                    <li>Accountability</li>
                    <li>Service navigation</li>
                </ul>
            </div>
            """
        )
        if st.button("Access Workforce Portal", type="primary", width="stretch"):
            st.session_state.entry_mode = "workforce"
            st.rerun()


def visible_role_label(role: str) -> str:
    return "Care Manager / Navigator" if role == "Care Coordinator" else role


def care_manager_label() -> str:
    return "care manager"


def sign_in(email: str, password: str, role: str | None = None, workforce: bool = False) -> None:
    users = DATA["users"]
    if workforce:
        role = "Care Coordinator"
    if role is None:
        role = "Patient / Caregiver"
    match = users[
        (users["email"].str.lower() == email.lower())
        & (users["password"] == password)
        & (users["role"] == role)
    ]
    if match.empty:
        st.error("Demo sign-in failed. Check the email, password, and selected portal.")
        return
    st.session_state.authenticated = True
    st.session_state.user = match.iloc[0].to_dict()
    st.session_state.nav_page = ROLE_PAGES[role][0]
    st.rerun()


def portal_login(mode: str) -> None:
    is_patient = mode == "patient"
    title = "Patient & Caregiver Portal" if is_patient else "Healthcare Workforce Portal"
    subtitle = (
        "A simple place to follow your care journey and contact your care manager."
        if is_patient
        else "Southlake internal coordination, accountability, and navigation workspace."
    )
    default_email = "patient.demo@connectedcare.ca" if is_patient else "maya.chen@connectedcare.ca"
    default_role = "Patient / Caregiver"
    hero_path = PATIENT_LOGIN_HERO_PATH if is_patient else HEALTHCARE_LOGIN_HERO_PATH
    html('<div class="login-page-frame">')
    left, right = st.columns([1.05, 0.95], gap="large", vertical_alignment="center")
    with left:
        st.image(str(hero_path), width="stretch")
    with right:
        html(
            f"""
            <div class="login-card-top">
                <div class="eyebrow">{'Patient access' if is_patient else 'Workforce access'}</div>
                <h1>{escape(title)}</h1>
                <p>{escape(subtitle)}</p>
            </div>
            """
        )
        with st.form(f"{mode}_login_form"):
            email = st.text_input("Email", value=default_email)
            password = st.text_input("Password", type="password", value="demo123")
            if is_patient:
                role = default_role
                st.text_input("Portal type", value=role, disabled=True)
            else:
                role = "Care Coordinator"
                st.caption("In production, workforce access and permissions would be assigned through the user account.")
            submitted = st.form_submit_button("Sign in", type="primary", width="stretch")
        if submitted:
            sign_in(email, password, role, workforce=not is_patient)
        with st.expander("View Demo Accounts"):
            st.html(f'<p class="helper">{demo_credentials(mode)}</p>')
        if st.button("Back to portal selection", width="stretch"):
            st.session_state.entry_mode = "landing"
            st.rerun()
    html("</div>")


def auth_gate() -> None:
    if st.session_state.entry_mode == "patient":
        portal_login("patient")
    elif st.session_state.entry_mode == "workforce":
        portal_login("workforce")
    else:
        landing_page()


def visible_patients() -> pd.DataFrame:
    patients = st.session_state.patients_state.copy()
    user = st.session_state.user
    role = user["role"]
    if role == "Patient / Caregiver":
        return patients[patients["patient_id"] == user["patient_id"]]
    if role == "Care Coordinator":
        return patients[
            (patients["assigned_coordinator"] == user["coordinator"])
            | (patients["assigned_coordinator"] == "Unassigned")
        ]
    if role == "Community Provider":
        return patients[
            patients["assigned_organizations"].str.contains(user["site"], case=False, na=False)
            & patients["consent_flags"].ne("Consent pending")
        ]
    if role == "Clinician / Specialist":
        return patients[
            patients["assigned_organizations"].str.contains(user["site"], case=False, na=False)
            & patients["consent_flags"].isin(["Consent confirmed", "Limited consent"])
        ]
    return patients


def user_organization() -> str:
    return str(st.session_state.user.get("site", "Southlake IDIS")).title()


def can_view_full_identity(patient: pd.Series) -> bool:
    user = st.session_state.user
    role = user["role"]
    if role == "Patient / Caregiver":
        return patient["patient_id"] == user.get("patient_id")
    if role == "Care Coordinator":
        return patient["assigned_coordinator"] == user.get("coordinator")
    return False


def patient_display_label(patient: pd.Series, include_name_if_allowed: bool = False) -> str:
    if include_name_if_allowed and can_view_full_identity(patient):
        return f"{patient['full_name']} - ID: {patient['coordination_id']}"
    return str(patient["coordination_id"])


def task_patient_label(row: pd.Series) -> str:
    user = st.session_state.get("user")
    if user and user.get("role") == "Care Coordinator" and row.get("owner") == user.get("coordinator"):
        return f"{row.get('patient', row.get('coordination_id'))} - ID: {row.get('coordination_id')}"
    return str(row.get("coordination_id") or row.get("patient_id"))


def audit_user_label(user: dict) -> str:
    if user["role"] == "Patient / Caregiver":
        return "Patient portal user"
    return user["name"]


def log_access(action: str, patient: pd.Series | None, data_category: str, purpose: str) -> None:
    user = st.session_state.user
    new_row = {
        "timestamp": pd.Timestamp.now().floor("min"),
        "user": audit_user_label(user),
        "role": user["role"],
        "organization": user_organization(),
        "action": action,
        "coordination_id": patient["coordination_id"] if patient is not None else "Aggregated",
        "data_category_accessed": data_category,
        "purpose": purpose,
    }
    st.session_state.audit_logs_state = pd.concat(
        [st.session_state.audit_logs_state, pd.DataFrame([new_row])],
        ignore_index=True,
    )


def minimum_necessary_note() -> None:
    if st.session_state.user["role"] != "Patient / Caregiver":
        st.caption("Assigned care managers can view patient identity. Non-assigned or external users see limited coordination information.")


def sign_out() -> None:
    st.session_state.authenticated = False
    st.session_state.user = None
    st.session_state.entry_mode = "landing"
    st.session_state.nav_page = None
    st.session_state.pending_nav_page = None


def role_shell() -> str:
    user = st.session_state.user
    options = ROLE_PAGES[user["role"]]
    if st.session_state.pending_nav_page in options:
        st.session_state.nav_page = st.session_state.pending_nav_page
        st.session_state.pending_nav_page = None
    if st.session_state.nav_page not in options:
        st.session_state.nav_page = options[0]
    with st.sidebar:
        initials = "".join(part[0] for part in user["name"].split()[:2]).upper()
        st.markdown(
            f"""
            <div class="sidebar-profile-card">
                <div class="sidebar-avatar">{escape(initials)}</div>
                <div>
                    <h3>Connected Care Hub</h3>
                    <p>{escape(user['name'])}</p>
                    <span>{escape(visible_role_label(user['role']))}</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            """
            <div class="sidebar-context-card">
                <strong>Secure coordination layer</strong>
                <span>Role-based view • Demo data only</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.radio("Navigation", options, key="nav_page")
        st.divider()
        st.button("Sign out", width="stretch", on_click=sign_out)
        st.caption("No real patient data. Existing systems remain source of truth.")
    return st.session_state.nav_page


def dashboard_hero() -> None:
    src = image_data_uri(DASHBOARD_HERO_PATH)
    img = f'<img src="{src}" alt="Connected care coordination">' if src else ""
    html(
        f"""
        <div class="hero-banner">
            {img}
            <div class="hero-overlay">
                <div class="hero-copy">
                    <div class="eyebrow">Southlake IDIS Sprint 2</div>
                    <h1>Care coordination that makes the next step visible.</h1>
                    <p>A secure layer for population segmentation, referral tracking, accountability, and care navigation across existing systems.</p>
                </div>
            </div>
        </div>
        """
    )


def alert_card(title: str, value: int, helper: str, icon: str) -> None:
    html(
        f"""
        <div class="alert-card">
            <div class="alert-icon">{escape(icon)}</div>
            <div>
                <div class="alert-title">{escape(title)}</div>
                <div class="alert-value">{value}</div>
                <div class="alert-helper">{escape(helper)}</div>
            </div>
        </div>
        """
    )


def insight_card(title: str, value: int, helper: str) -> None:
    html(
        f"""
        <div class="insight-card">
            <div class="insight-value">{value}</div>
            <div class="insight-title">{escape(title)}</div>
            <div class="insight-helper">{escape(helper)}</div>
        </div>
        """
    )


def donut_chart(patients: pd.DataFrame) -> None:
    counts = patients["segment"].value_counts().rename_axis("Segment").reset_index(name="Patients")
    colors = ["#005C83", "#15847D", "#62B6CB", "#93D5CA"]
    chart = (
        alt.Chart(counts)
        .mark_arc(innerRadius=70, outerRadius=118, cornerRadius=4)
        .encode(
            theta=alt.Theta("Patients:Q"),
            color=alt.Color("Segment:N", scale=alt.Scale(range=colors), legend=alt.Legend(orient="bottom")),
            tooltip=["Segment:N", "Patients:Q"],
        )
        .properties(height=310)
    )
    st.altair_chart(chart, use_container_width=True)


def population_distribution(patients: pd.DataFrame) -> None:
    rows = []
    total = len(patients)
    for segment in ["3A", "3AB", "3AC", "Palliative"]:
        count = int((patients["segment"] == segment).sum())
        pct = int(round(count / total * 100)) if total else 0
        rows.append(
            f"""
            <div class="distribution-row">
                <div class="distribution-label"><strong>{escape(segment)}</strong><span>{count} patients</span></div>
                <div class="distribution-track"><div class="distribution-fill" style="width:{pct}%"></div></div>
                <div class="distribution-percent">{pct}%</div>
            </div>
            """
        )
    html(f'<div class="content-card"><h3>Population distribution</h3>{"".join(rows)}</div>')


def pathway_health() -> None:
    rows = [
        ("Referral intake", 72, "2 delayed responses"),
        ("Assessment", 86, "Strong throughput"),
        ("Care manager assignment", 68, "2 patients unassigned"),
        ("Specialist review", 54, "Primary bottleneck"),
        ("Home care activation", 78, "Coverage follow-up pending"),
    ]
    html_rows = []
    for label, value, note in rows:
        kind = "pathway-good" if value >= 80 else "pathway-watch" if value >= 65 else "pathway-risk"
        html_rows.append(
            f"""
            <div class="pathway-row">
                <div class="pathway-top"><strong>{escape(label)}</strong><span>{value}%</span></div>
                <div class="pathway-track"><div class="pathway-fill {kind}" style="width:{value}%"></div></div>
                <div class="pathway-note">{escape(note)}</div>
            </div>
            """
        )
    html(f'<div class="content-card pathway-card">{"".join(html_rows)}</div>')


def recommended_next_step(patient: pd.Series, appointments: pd.DataFrame | None = None) -> str:
    referral_status = str(patient.get("referral_status", "")).lower()
    current_status = str(patient.get("current_status", "")).lower()
    assigned = str(patient.get("assigned_coordinator", ""))
    if assigned == "Unassigned":
        return "Assign accountable care manager before the next transition."
    if "delayed" in referral_status or "overdue" in current_status:
        return "Contact intake queue and update patient/family on expected response window."
    if appointments is not None and not appointments.empty:
        appt_statuses = " ".join(appointments["status"].astype(str).str.lower().tolist())
        if any(term in appt_statuses for term in ["scheduled", "booked", "confirmed"]):
            return "Confirm patient has appointment details and transportation support if needed."
        if any(term in appt_statuses for term in ["requested", "awaiting"]):
            return "Track appointment confirmation and notify patient/family when time is confirmed."
    if "follow-up" in current_status or "pending" in current_status:
        return "Assign follow-up owner and document expected next contact."
    if "submitted" in referral_status:
        return "Confirm referral package is complete and document expected response window."
    return str(patient.get("next_action", "Document the next coordination action and responsible owner."))


def recommendation_card(patient: pd.Series, appointments: pd.DataFrame | None = None) -> None:
    html(
        f"""
        <div class="recommendation-card">
            <div class="patient-card-label">Coordination recommendation only</div>
            <h3>Recommended next step</h3>
            <p>{escape(recommended_next_step(patient, appointments))}</p>
        </div>
        """
    )


def care_team_updates(patient: pd.Series) -> list[tuple[str, str]]:
    return [
        ("Cardiology Intake", "Referral package received; expected response window requested."),
        ("Care Manager", f"{patient['assigned_coordinator']} is tracking the next coordination action."),
        ("Home Care Team", "Visit status will be updated when partner confirmation is received."),
        ("Community Partner", "Transportation option can be confirmed if appointment timing requires it."),
    ]


def care_team_updates_panel(patient: pd.Series) -> None:
    rows = "".join(
        f"""
        <div class="partner-update-row">
            <strong>{escape(source)}</strong>
            <span>{escape(update)}</span>
        </div>
        """
        for source, update in care_team_updates(patient)
    )
    html(f'<div class="content-card partner-updates-card"><h3>Care Team Updates</h3>{rows}</div>')


def row_value(row: pd.Series, key: str, default: str = "") -> str:
    value = row.get(key, default)
    if pd.isna(value):
        return default
    return str(value)


def enriched_appointments(patient_id: str) -> pd.DataFrame:
    appointments = DATA["appointments"][DATA["appointments"]["patient_id"] == patient_id].sort_values("appointment_date").copy()
    defaults = {
        "appointment_time": "Time pending",
        "follow_up_owner": "Assigned care manager",
        "next_step_after_appointment": "Confirm the next coordination step after the appointment.",
        "patient_notified": "No",
        "appointment_type": "Appointment",
        "location": "To be confirmed",
        "status": "Requested",
    }
    for column, default in defaults.items():
        if column not in appointments.columns:
            appointments[column] = default
        else:
            appointments[column] = appointments[column].fillna(default)
    return appointments


def appointment_card(appt: pd.Series, patient_facing: bool = False) -> None:
    appointment_type = row_value(appt, "appointment_type", "Appointment")
    status = row_value(appt, "status", "Requested")
    appointment_time = row_value(appt, "appointment_time", "Time pending")
    location = row_value(appt, "location", "To be confirmed")
    owner = row_value(appt, "follow_up_owner", "Assigned care manager")
    next_step = row_value(appt, "next_step_after_appointment", "Confirm the next coordination step after the appointment.")
    patient_notified = row_value(appt, "patient_notified", "No")
    status_text = plain_status_text(status) if patient_facing else f"{appointment_type} {status.lower()}. Follow-up owner: {owner}."
    notified = "You have been notified" if patient_notified.lower() == "yes" else "Notification pending"
    if not patient_facing:
        notified = f"Patient notified: {patient_notified}"
    html(
        f"""
        <div class="appointment-visibility-card">
            <div class="patient-card-label">Appointment visibility</div>
            <h3>{escape(appointment_type)}</h3>
            <p>{badge(status, status_kind(status))}{badge(notified, status_kind(patient_notified))}</p>
            <p><strong>Date / time:</strong> {escape(display_date(appt['appointment_date']))} at {escape(appointment_time)}</p>
            <p><strong>Location:</strong> {escape(location)}</p>
            <p><strong>Follow-up owner:</strong> {escape(owner)}</p>
            <p><strong>Next step after appointment:</strong> {escape(next_step)}</p>
            <p>{escape(status_text)}</p>
        </div>
        """
    )


def overview_dashboard(admin: bool = False) -> None:
    patients = st.session_state.patients_state
    tasks = st.session_state.tasks_state
    visible = visible_patients() if st.session_state.get("user") and st.session_state.user["role"] == "Care Coordinator" and not admin else patients
    appointments = DATA["appointments"]
    dashboard_hero()

    st.markdown("### Today's Care Manager Priorities" if not admin else "### Today's Coordination Priorities")
    critical_referrals = visible[visible["referral_status"].eq("Delayed")]
    missing = visible[visible["assigned_coordinator"].eq("Unassigned")]
    escalation = visible[visible["risk_level"].isin(["Critical", "High"]) & visible["current_status"].str.contains("overdue|delayed|needed|pending", case=False)]
    a, b, c = st.columns(3)
    with a:
        alert_card("Critical referrals", len(critical_referrals), "Require intake escalation today", "!")
    with b:
        alert_card("Missing care managers", len(missing), "Need accountable owner assignment", "+")
    with c:
        alert_card("Escalations required", len(escalation), "High-priority coordination signals", "^")

    if not admin:
        my_ids = set(visible["patient_id"])
        appts_window = appointments[
            appointments["patient_id"].isin(my_ids)
            & appointments["appointment_date"].between(pd.Timestamp("2026-06-01"), pd.Timestamp("2026-06-07"))
        ]
        follow_up = visible[visible["current_status"].str.contains("follow-up|pending|overdue|delayed", case=False, na=False)]
        p1, p2, p3, p4 = st.columns(4)
        with p1:
            insight_card("My assigned records", int((visible["assigned_coordinator"] == st.session_state.user["coordinator"]).sum()), "Care manager queue")
        with p2:
            insight_card("Appointments this week", len(appts_window), "Visibility after booking")
        with p3:
            insight_card("Need follow-up", len(follow_up), "Owner or next action")
        with p4:
            insight_card("Partner updates", 4, "New shared signals")
        priority_rows = []
        for _, row in visible.head(4).iterrows():
            appts = enriched_appointments(row["patient_id"])
            priority_rows.append(
                f"""
                <div class="morning-priority-row">
                    <strong>{escape(row['coordination_id'])}</strong>
                    <span>{escape(recommended_next_step(row, appts))}</span>
                </div>
                """
            )
        html(f'<div class="content-card morning-priority-card"><h3>What needs attention this morning</h3>{"".join(priority_rows)}</div>')

    st.markdown("### Population Health Overview")
    pop_left, pop_right = st.columns([0.92, 1.08], gap="large")
    with pop_left:
        donut_chart(patients)
    with pop_right:
        population_distribution(patients)

    st.markdown("### Care Journey Insights")
    insight_cols = st.columns(4)
    insights = [
        ("Waiting >14 days", int((patients["last_interaction"] < pd.Timestamp("2026-05-14")).sum()), "Follow-up review needed"),
        ("Referrals without response", len(critical_referrals), "Specialist intake signal"),
        ("Missing next action", int(patients["next_action"].isna().sum()), "Coordination clarity"),
        ("No assigned care manager", len(missing), "Accountability gap"),
    ]
    for col, item in zip(insight_cols, insights):
        with col:
            insight_card(*item)

    st.markdown("### Recent Activity Feed")
    recent = st.session_state.audit_logs_state.sort_values("timestamp", ascending=False).head(5)
    feed = []
    for _, row in recent.iterrows():
        patient = "" if row["coordination_id"] == "Aggregated" else f" for {escape(row['coordination_id'])}"
        feed.append(
            f'<div class="activity-item"><strong>{escape(row["user"])}</strong> {escape(row["action"].lower())}{patient}<br><span class="muted">{short_date(row["timestamp"])} | {escape(row["data_category_accessed"])}</span></div>'
        )
    html(f'<div class="content-card">{"".join(feed)}</div>')

    st.markdown("### Care Pathway Health")
    pathway_health()


def style_registry(df: pd.DataFrame):
    def color_cell(value: str, column: str) -> str:
        if column == "Segment":
            return "background-color: #eaf5fb; color: #1f6383; font-weight: 700;"
        if column == "Risk":
            return {
                "Low": "background-color: #eaf6f1; color: #26735f; font-weight: 700;",
                "Medium": "background-color: #fff6df; color: #956313; font-weight: 700;",
                "High": "background-color: #fbeded; color: #a13838; font-weight: 700;",
                "Critical": "background-color: #fbeded; color: #a13838; font-weight: 800;",
            }.get(str(value), "")
        if column == "Status":
            return "background-color: #eef3f5; color: #526977; font-weight: 700;"
        return ""

    def apply(row: pd.Series) -> list[str]:
        return [color_cell(row[col], col) for col in row.index]

    return df.style.apply(apply, axis=1)


def registry_summary_cards(patients: pd.DataFrame, filtered: pd.DataFrame, role: str) -> None:
    delayed = int(filtered["referral_status"].eq("Delayed").sum())
    missing = int(filtered["assigned_coordinator"].eq("Unassigned").sum())
    consent_ready = int(filtered["consent_flags"].eq("Consent confirmed").sum())
    html(
        f"""
        <div class="registry-summary-grid">
            <div class="registry-summary-card">
                <span>Visible records</span>
                <strong>{len(filtered)}</strong>
                <p>{escape(visible_role_label(role))} view</p>
            </div>
            <div class="registry-summary-card">
                <span>Delayed referrals</span>
                <strong>{delayed}</strong>
                <p>Need follow-up</p>
            </div>
            <div class="registry-summary-card">
                <span>Missing care manager</span>
                <strong>{missing}</strong>
                <p>Assignment gap</p>
            </div>
            <div class="registry-summary-card">
                <span>Consent confirmed</span>
                <strong>{consent_ready}</strong>
                <p>Out of {len(patients)} accessible</p>
            </div>
        </div>
        """
    )


def registry_record_card(patient: pd.Series, role: str) -> None:
    title = patient["full_name"] if can_view_full_identity(patient) else patient["coordination_id"]
    subtitle_parts = [
        f"ID: {patient['coordination_id']}" if can_view_full_identity(patient) else f"Segment {patient['segment']}",
        f"Care manager: {patient['assigned_coordinator']}",
        patient["consent_flags"],
    ]
    if can_view_full_identity(patient) and role == "Care Coordinator":
        subtitle_parts.append("Assigned care manager identity access")
    details = [
        ("Current stage", patient["current_care_stage"]),
        ("Next action", patient["next_action"]),
        ("Service need", patient["service_need"]),
        ("Referral status", patient["referral_status"]),
    ]
    detail_html = "".join(
        f"""
        <div class="registry-field">
            <span>{escape(label)}</span>
            <strong>{escape(str(value))}</strong>
        </div>
        """
        for label, value in details
    )
    html(
        f"""
        <div class="registry-record-card">
            <div class="registry-record-top">
                <div>
                    <div class="registry-id">{escape(str(title))}</div>
                    <div class="registry-subline">{escape(' | '.join(str(part) for part in subtitle_parts))}</div>
                </div>
                <div class="registry-badges">
                    {badge(patient['segment'], segment_kind(patient['segment']))}
                    {badge(patient['risk_level'] + ' risk', risk_kind(patient['risk_level']))}
                    {badge(patient['referral_status'], status_kind(patient['referral_status']))}
                    {badge(patient['consent_flags'], status_kind(patient['consent_flags']))}
                </div>
            </div>
            <div class="registry-record-grid">{detail_html}</div>
        </div>
        """
    )


def open_patient_profile_button(patient: pd.Series, index: int) -> None:
    if st.button("View coordination profile", key=f"registry-open-{patient['patient_id']}-{index}", width="stretch"):
        st.session_state.selected_patient_id = patient["patient_id"]
        target = "Patient Detail Page" if "Patient Detail Page" in ROLE_PAGES[st.session_state.user["role"]] else st.session_state.nav_page
        st.session_state.pending_nav_page = target
        st.rerun()


def registry_page() -> None:
    role = st.session_state.user["role"]
    patients = visible_patients().reset_index(drop=True)
    section_header(
        "Patient Registry",
        "Search and filter coordination records with role-based identity access.",
    )
    if role != "Patient / Caregiver":
        if role == "Care Coordinator":
            privacy_copy = "Assigned care managers can view patient names for records they own. Unassigned or external views continue to use coordination IDs."
        else:
            privacy_copy = "Displaying coordination IDs by default. Access is limited by role, organization, consent, and task context."
        html(
            f"""
            <div class="registry-privacy-note">
                <strong>Role-based identity access.</strong>
                <span>{escape(privacy_copy)}</span>
            </div>
            """
        )
    search = st.text_input("Search by coordination ID or care manager", placeholder="Search coordination ID, care manager, or next action")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        segments = st.multiselect("Segment", sorted(patients["segment"].unique()), default=sorted(patients["segment"].unique()))
    with c2:
        risks = st.multiselect("Risk", ["Critical", "High", "Medium", "Low"], default=["Critical", "High", "Medium", "Low"])
    with c3:
        coordinators = st.multiselect("Care Manager", sorted(patients["assigned_coordinator"].unique()), default=sorted(patients["assigned_coordinator"].unique()))
    with c4:
        statuses = st.multiselect("Status", sorted(patients["referral_status"].unique()), default=sorted(patients["referral_status"].unique()))

    filtered = patients[
        patients["segment"].isin(segments)
        & patients["risk_level"].isin(risks)
        & patients["assigned_coordinator"].isin(coordinators)
        & patients["referral_status"].isin(statuses)
    ].copy()
    if search:
        text = search.lower()
        mask = (
            filtered["coordination_id"].str.lower().str.contains(text)
            | filtered["assigned_coordinator"].str.lower().str.contains(text)
            | filtered["next_action"].str.lower().str.contains(text)
        )
        if role == "Patient / Caregiver":
            mask = mask | filtered["full_name"].str.lower().str.contains(text)
        elif role == "Care Coordinator":
            allowed_names = filtered.apply(can_view_full_identity, axis=1)
            mask = mask | (allowed_names & filtered["full_name"].str.lower().str.contains(text))
        filtered = filtered[mask]

    registry_summary_cards(patients, filtered, role)

    registry_columns = {
        "Patient / Caregiver": [
            "patient_id",
            "coordination_id",
            "segment",
            "risk_level",
            "assigned_coordinator",
            "current_care_stage",
            "next_action",
            "referral_status",
            "consent_flags",
        ],
        "Care Coordinator": [
            "patient_id",
            "coordination_id",
            "segment",
            "risk_level",
            "assigned_coordinator",
            "current_care_stage",
            "next_action",
            "referral_status",
            "consent_flags",
        ],
        "Clinician / Specialist": [
            "patient_id",
            "coordination_id",
            "segment",
            "referral_status",
            "current_care_stage",
            "current_status",
            "assigned_coordinator",
            "consent_flags",
        ],
        "Community Provider": [
            "patient_id",
            "coordination_id",
            "service_need",
            "current_status",
            "assigned_coordinator",
            "next_action",
            "referral_status",
            "consent_flags",
        ],
        "System Admin": [
            "patient_id",
            "coordination_id",
            "segment",
            "risk_level",
            "referral_status",
            "assigned_coordinator",
            "consent_flags",
        ],
    }
    table = filtered[registry_columns.get(role, registry_columns["Care Coordinator"])].rename(
        columns={
            "coordination_id": "Coordination ID",
            "segment": "Segment",
            "risk_level": "Risk",
            "assigned_coordinator": "Care Manager",
            "current_care_stage": "Current Stage",
            "current_status": "Service / Coordination Status",
            "service_need": "Service Need",
            "next_action": "Next Action",
            "referral_status": "Status",
            "consent_flags": "Consent",
        }
    )
    if role == "Patient / Caregiver":
        table.insert(1, "Name", filtered["full_name"].values)
    elif role == "Care Coordinator":
        table.insert(
            1,
            "Patient",
            filtered.apply(lambda row: row["full_name"] if can_view_full_identity(row) else row["coordination_id"], axis=1).values,
        )

    html(
        f"""
        <div class="registry-results-header">
            <div>
                <h3>Coordination records</h3>
                <p>{len(table)} records visible for {escape(role)}.</p>
            </div>
            <span>Minimum necessary view</span>
        </div>
        """
    )
    if filtered.empty:
        st.info("No coordination records match the current filters.")
        return
    for index, (_, row) in enumerate(filtered.iterrows()):
        registry_record_card(row, role)
        open_patient_profile_button(row, index)

    with st.expander("Compact table view"):
        st.dataframe(
            style_registry(table.drop(columns=["patient_id"])),
            width="stretch",
            hide_index=True,
        )


def patient_selector() -> pd.Series:
    patients = visible_patients().reset_index(drop=True)
    selected = st.session_state.get("selected_patient_id")
    if selected not in patients["patient_id"].tolist():
        selected = patients.iloc[0]["patient_id"]
        st.session_state.selected_patient_id = selected
    default_index = patients["patient_id"].tolist().index(selected)
    labels = [patient_display_label(row, include_name_if_allowed=True) for _, row in patients.iterrows()]
    label = st.selectbox("Select coordination record", labels, index=default_index)
    patient = patients.iloc[labels.index(label)]
    st.session_state.selected_patient_id = patient["patient_id"]
    return patient


def render_coordinator_summary(patient: pd.Series, identity_allowed: bool) -> None:
    if identity_allowed or st.session_state.user["role"] == "Patient / Caregiver":
        contact_title = patient["primary_contact"]
        contact_note = patient["primary_phone"]
    else:
        contact_title = "Protected identity contact"
        contact_note = "Route through assigned care manager"
    initials = "".join(part[0] for part in str(patient["assigned_coordinator"]).split()[:2]).upper()
    items = [
        ("Primary contact", contact_title, contact_note),
        ("Service need", patient["service_need"], patient["community_zone"]),
        ("Current stage", patient["current_care_stage"], patient["current_status"]),
    ]
    item_html = "".join(
        f"""
        <div class="coordination-summary-item">
            <span>{escape(label)}</span>
            <strong>{escape(str(value))}</strong>
            <p>{escape(str(note))}</p>
        </div>
        """
        for label, value, note in items
    )
    html(
        f"""
        <div class="coordinator-summary-panel">
            <div class="coordinator-owner-card">
                <div class="coordinator-avatar-large">{escape(initials)}</div>
                <div>
                    <div class="patient-card-label">Care Manager Summary</div>
                    <h3>{escape(patient['assigned_coordinator'])}</h3>
                    <p>Accountable navigation owner for this coordination record.</p>
                    <div>
                        {badge(patient['coordination_id'], 'blue')}
                        {badge(patient['consent_flags'], status_kind(patient['consent_flags']))}
                    </div>
                </div>
            </div>
            <div class="coordination-summary-grid">{item_html}</div>
            <div class="coordination-next-action">
                <span>Next coordination action</span>
                <strong>{escape(patient['next_action'])}</strong>
            </div>
        </div>
        """
    )


def patient_detail_page() -> None:
    patient = patient_selector()
    patient_id = patient["patient_id"]
    identity_allowed = can_view_full_identity(patient)
    identity_text = patient["full_name"] if identity_allowed else "Patient name limited by role-based access"
    header_title = patient["full_name"] if identity_allowed else patient["coordination_id"]
    id_line = f"Coordination ID: {patient['coordination_id']}" if identity_allowed else "Identity protected for this view"
    log_access(
        "viewed coordination profile",
        patient,
        "Minimum necessary coordination profile",
        "Care coordination review",
    )
    html(
        f"""
        <div class="patient-header">
            <h2>{escape(header_title)}</h2>
            <div>
                {badge(patient['segment'], segment_kind(patient['segment']))}
                {badge(patient['risk_level'] + ' risk', risk_kind(patient['risk_level']))}
                {badge(patient['referral_status'], status_kind(patient['referral_status']))}
                {badge(patient['consent_flags'], status_kind(patient['consent_flags']))}
            </div>
            <p><strong>{escape(id_line)}</strong></p>
            <p><strong>Identity:</strong> {escape(identity_text)}</p>
            <p><strong>Assigned care manager:</strong> {escape(patient['assigned_coordinator'])}</p>
        </div>
        """
    )

    render_coordinator_summary(patient, identity_allowed)

    team = DATA["care_team"][DATA["care_team"]["patient_id"] == patient_id].copy()
    team["role"] = team["role"].replace({"Care Coordinator": "Care Manager / Navigator"})
    tasks = st.session_state.tasks_state[st.session_state.tasks_state["patient_id"] == patient_id].copy()
    referrals = DATA["referrals"][DATA["referrals"]["patient_id"] == patient_id].copy()
    appointments = enriched_appointments(patient_id)
    interactions = DATA["timeline"][DATA["timeline"]["patient_id"] == patient_id].sort_values("event_date", ascending=False).head(3)

    left, right = st.columns([1.15, 0.85], gap="large")
    with left:
        recommendation_card(patient, appointments)
        st.markdown("### Care Team")
        if not identity_allowed and st.session_state.user["role"] != "Patient / Caregiver":
            team["name"] = team["role"].where(team["role"].ne("Primary caregiver"), "Caregiver contact protected")
            team["contact"] = team["contact"].where(team["organization"].ne("Family"), "Protected")
        st.dataframe(team[["name", "role", "organization", "contact"]], width="stretch", hide_index=True)
        st.markdown("### Journey Timeline")
        render_timeline(DATA["timeline"][DATA["timeline"]["patient_id"] == patient_id])
        st.markdown("### Care Team Updates")
        care_team_updates_panel(patient)
        st.markdown("### Coordination Gaps")
        content_card("Missing information", escape(patient["missing_information"]), badge("Coordination gap", "amber"))
    with right:
        st.markdown("### Care Plan Snapshot")
        content_card("Coordination-relevant summary", escape(patient["care_plan_snapshot"]), badge("Not full medical record", "blue"))
        st.markdown("### Referral Status")
        if not referrals.empty:
            referrals["submitted_date"] = referrals["submitted_date"].dt.strftime("%Y-%m-%d")
        st.dataframe(referrals[["service", "submitted_date", "status", "owner", "next_step"]], width="stretch", hide_index=True)
        st.markdown("### Appointment Visibility")
        if appointments.empty:
            st.info("No appointment visibility signals are listed for this record.")
        else:
            for _, appt in appointments.iterrows():
                appointment_card(appt, patient_facing=False)
        st.markdown("### Active Tasks")
        if not tasks.empty:
            tasks["due_date"] = tasks["due_date"].dt.strftime("%Y-%m-%d")
        st.dataframe(tasks[["priority", "task_type", "owner", "due_date", "status", "next_step"]], width="stretch", hide_index=True)
        st.markdown("### Recent Interactions")
        for _, event_row in interactions.iterrows():
            st.write(f"{short_date(event_row['event_date'])}: {event_row['event_title']} ({event_row['source_system']})")


def task_action(task_id: str, action: str) -> None:
    idx = st.session_state.tasks_state["task_id"] == task_id
    row = st.session_state.tasks_state.loc[idx].iloc[0]
    patient_match = st.session_state.patients_state[st.session_state.patients_state["patient_id"] == row["patient_id"]]
    patient = patient_match.iloc[0] if not patient_match.empty else None
    if action == "Mark complete":
        st.session_state.tasks_state.loc[idx, "status"] = "Completed"
    elif action == "Reassign to me":
        st.session_state.tasks_state.loc[idx, "owner"] = st.session_state.user["name"]
    elif action == "Add note":
        st.session_state.updates.append(f"Note added to {task_id} for {row['coordination_id']}.")
        st.toast("Mock note added.")
    log_access(action.lower(), patient, "Coordination task", "Task board update")


def kanban_card(row: pd.Series) -> None:
    html(
        f"""
        <div class="kanban-card">
            <h4>{escape(task_patient_label(row))}</h4>
            <div>{badge(row['priority'], risk_kind(row['priority']))}{badge(row['status'], status_kind(row['status']))}</div>
            <p><strong>{escape(row['task_type'])}</strong></p>
            <p>Owner: {escape(row['owner'])}</p>
            <p>Due: {short_date(row['due_date'])}</p>
            <p>Status: {escape(row['status'])}</p>
        </div>
        """
    )
    with st.popover("Actions"):
        for action in ["Mark complete", "Reassign to me", "Add note"]:
            if st.button(action, key=f"{action}-{row['task_id']}", width="stretch"):
                task_action(row["task_id"], action)
                st.rerun()


def task_priority_rank(priority: str) -> int:
    return {"Critical": 0, "High": 1, "Medium": 2, "Low": 3}.get(str(priority), 4)


def task_summary_tile(label: str, value: int, helper: str, kind: str = "blue") -> None:
    html(
        f"""
        <div class="task-summary-card task-summary-{kind}">
            <span>{escape(label)}</span>
            <strong>{value}</strong>
            <p>{escape(helper)}</p>
        </div>
        """
    )


def compact_task_row(row: pd.Series) -> None:
    due = pd.to_datetime(row["due_date"]).strftime("%b %-d, %Y")
    html(
        f"""
        <div class="task-row-card">
            <div class="task-row-main">
                <div class="task-row-title">
                    <strong>{escape(task_patient_label(row))}</strong>
                    <span>{badge(row['priority'], risk_kind(row['priority']))}{badge(row['status'], status_kind(row['status']))}</span>
                </div>
                <h3>{escape(row['task_type'])}</h3>
                <p>{escape(row['next_step'])}</p>
            </div>
            <div class="task-row-meta">
                <span>Owner</span>
                <strong>{escape(row['owner'])}</strong>
                <span>Due</span>
                <strong>{escape(due)}</strong>
            </div>
        </div>
        """
    )
    with st.popover("Actions", use_container_width=False):
        st.caption(f"Task {row['task_id']} | {task_patient_label(row)}")
        for action in ["Mark complete", "Reassign to me", "Add note"]:
            if st.button(action, key=f"compact-{action}-{row['task_id']}", width="stretch"):
                task_action(row["task_id"], action)
                st.rerun()


def coordination_tasks_page() -> None:
    section_header(
        "Coordination Tasks",
        "A professional work board for non-clinical coordination actions.",
    )
    tasks = st.session_state.tasks_state.copy()
    tasks["due_date"] = pd.to_datetime(tasks["due_date"])
    today = pd.Timestamp("2026-06-04")
    active = tasks[tasks["status"].ne("Completed")].copy()
    overdue = active[active["due_date"] < today]
    due_week = active[active["due_date"].between(today, today + pd.Timedelta(days=7))]

    a, b, c, d = st.columns(4, gap="medium")
    with a:
        task_summary_tile("Critical", int(active["priority"].eq("Critical").sum()), "Highest priority items", "red")
    with b:
        task_summary_tile("Overdue", len(overdue), "Need action now", "amber")
    with c:
        task_summary_tile("Due this week", len(due_week), "Upcoming coordination work", "blue")
    with d:
        task_summary_tile("In progress", int(tasks["status"].eq("In progress").sum()), "Already being handled", "green")

    html(
        """
        <div class="task-toolbar-card">
            <strong>Task worklist</strong>
            <span>Use the filters below to narrow the board without scrolling through every lane.</span>
        </div>
        """
    )
    search_col, view_col, priority_col = st.columns([1.25, 1, 1], gap="medium")
    with search_col:
        query = st.text_input("Search tasks", placeholder="Search coordination ID, owner, task, or next step")
    with view_col:
        view = st.radio("Task view", ["Needs attention", "All active", "Completed"], horizontal=True)
    with priority_col:
        priority_filter = st.multiselect(
            "Priority",
            ["Critical", "High", "Medium", "Low"],
            default=["Critical", "High", "Medium", "Low"],
        )

    filtered = tasks.copy()
    if view == "Needs attention":
        filtered = filtered[
            (filtered["status"].ne("Completed"))
            & ((filtered["priority"].isin(["Critical", "High"])) | (filtered["due_date"] <= today + pd.Timedelta(days=7)))
        ]
    elif view == "All active":
        filtered = filtered[filtered["status"].ne("Completed")]
    else:
        filtered = filtered[filtered["status"].eq("Completed")]

    if priority_filter:
        filtered = filtered[filtered["priority"].isin(priority_filter)]
    if query:
        haystack = filtered[["coordination_id", "owner", "task_type", "next_step", "status"]].astype(str).agg(" ".join, axis=1)
        filtered = filtered[haystack.str.contains(query, case=False, na=False)]

    if filtered.empty:
        st.info("No tasks match the current filters.")
        return

    filtered = filtered.assign(priority_rank=filtered["priority"].map(task_priority_rank)).sort_values(["priority_rank", "due_date"])
    st.caption(f"Showing {len(filtered)} task{'s' if len(filtered) != 1 else ''}.")
    for _, row in filtered.iterrows():
        compact_task_row(row)


SERVICE_LOCATIONS = {
    "Heart failure clinic": (44.0612, -79.4563),
    "Virtual hospital": (44.0561, -79.4512),
    "Home care": (44.0488, -79.4801),
    "Palliative support": (44.0694, -79.4388),
    "Mental health support": (44.0536, -79.4218),
    "Social support": (44.0715, -79.4688),
    "Transportation support": (44.0667, -79.4304),
    "Community Clinic": (44.0438, -79.4632),
}


def service_category(service: pd.Series) -> str:
    text = f"{service.get('service_type', '')} {service.get('service', '')} {service.get('contact_pathway', '')}".lower()
    if "virtual" in text:
        return "Virtual Care"
    if "transport" in text:
        return "Transportation"
    if "home" in text or "community care" in text or "palliative" in text:
        return "Home & Community"
    if "social" in text or "mental" in text or "community support" in text:
        return "Social Support"
    return "Clinical"


def service_map_points(services: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for _, service in services.iterrows():
        lat, lon = SERVICE_LOCATIONS.get(service["service"], (44.0592, -79.4526))
        rows.append({"service": service["service"], "latitude": lat, "longitude": lon})
    return pd.DataFrame(rows)


def add_service_form() -> None:
    with st.expander("+ Add Service / Partner"):
        with st.form("add_service_partner_form"):
            name = st.text_input("Service / Organization Name")
            service_type = st.selectbox("Service Type", ["Clinical", "Home & Community", "Social Support", "Transportation", "Virtual Care"])
            address = st.text_input("Address / Location")
            region = st.text_input("City / Region", value="Newmarket")
            contact = st.text_input("Contact Person")
            phone_email = st.text_input("Phone / Email")
            notes = st.text_area("Notes")
            best_fit = st.selectbox("Best-fit segment", ["3A", "3AB", "3AC", "Palliative", "3A, Palliative", "All segments"])
            capacity = st.selectbox("Availability / Capacity", ["Available", "Limited capacity", "Waitlist", "By appointment"])
            submitted = st.form_submit_button("Save service", type="primary")
        if submitted:
            if not name:
                st.warning("Please enter a service or organization name.")
                return
            new_row = {
                "service": name,
                "service_type": service_type,
                "eligibility": notes or "Eligibility to be confirmed by care manager.",
                "referral_requirement": "Care manager referral or partner confirmation",
                "contact_pathway": f"{contact} | {phone_email} | {address}, {region}",
                "availability_status": capacity,
                "average_wait": "Newly added; capacity to be confirmed",
                "best_fit_segment": best_fit,
            }
            st.session_state.services_state = pd.concat(
                [st.session_state.services_state, pd.DataFrame([new_row])],
                ignore_index=True,
            )
            st.success("Service added to the navigation directory.")


def service_navigation_page() -> None:
    section_header(
        "Service Navigation",
        "A service directory and referral routing view for matching patients to available supports.",
    )
    services = st.session_state.services_state.copy()
    categories = ["All services", "Clinical", "Home & Community", "Social Support", "Transportation", "Virtual Care"]
    left, right = st.columns([0.95, 1.05], gap="large")
    with left:
        html(
            """
            <div class="patient-feature-card">
                <div class="patient-card-label">Workforce navigation</div>
                <h2>Service and partner directory</h2>
                <p>Map nearby partner services, capacity signals, and referral pathways for care manager routing.</p>
            </div>
            """
        )
        html(
            """
            <div class="service-filter-callout">
                <strong>Filter service directory</strong>
                <span>Select a service type before routing or adding a partner.</span>
            </div>
            """
        )
        selected_category = st.radio("Service type", categories, horizontal=True, label_visibility="collapsed")
        if st.session_state.user["role"] == "Care Coordinator":
            add_service_form()
    with right:
        html('<div class="patient-dashboard-panel"><h3>Service map</h3><p class="muted">Approximate demo locations around Southlake and community partner sites.</p></div>')
        st.map(service_map_points(services), latitude="latitude", longitude="longitude", size=82)

    if selected_category != "All services":
        services = services[services.apply(service_category, axis=1).eq(selected_category)]

    st.markdown("### Service directory")
    st.caption(f"Showing {len(services)} service{'s' if len(services) != 1 else ''} for {selected_category}.")
    for _, service in services.iterrows():
        html(
            f"""
            <div class="service-card">
                <h3>{escape(service['service'])}</h3>
                <p>{badge(service['service_type'], 'teal')} {badge(service['availability_status'], status_kind(service['availability_status']))} {badge('Best fit: ' + service['best_fit_segment'], 'blue')} {badge(service_category(service), 'gray')}</p>
                <p><strong>Eligibility:</strong> {escape(service['eligibility'])}</p>
                <p><strong>Referral requirement:</strong> {escape(service['referral_requirement'])}</p>
                <p><strong>Contact pathway:</strong> {escape(service['contact_pathway'])}</p>
                <p><strong>Average wait / capacity:</strong> {escape(service['average_wait'])}</p>
            </div>
            """
        )
        if st.button("Refer / route patient", key=f"route-{service['service']}"):
            st.toast(f"Mock route started for {service['service']}.")


def interoperability_privacy_page() -> None:
    section_header(
        "Interoperability / Privacy",
        "How the hub sits above existing systems without becoming the clinical source of truth.",
    )
    html(
        """
        <div class="content-card">
            <h3>Architecture view</h3>
            <p>Epic, referral systems, virtual care, community clinics, home care, and patient portals connect to Connected Care Hub through minimum necessary coordination signals.</p>
            <p>The hub displays owner, status, next action, timeline events, service gaps, consent indicators, and audit records.</p>
        </div>
        """
    )
    html(
        """
        <div class="content-card">
            <h3>Identity-Separated Coordination Model</h3>
            <p>Existing systems remain the source of truth. Full patient identity is not broadly shared through the hub.</p>
            <p>Workforce users see coordination IDs by default. Access is controlled by role, organization, consent, and task context.</p>
            <p>Every access is audit logged. The hub supports coordination without becoming a shared full medical record.</p>
        </div>
        """
    )
    html(
        """
        <div class="content-card">
            <h3>Future Integrations</h3>
            <p>Potential integration pathways include Epic and other source EMR systems, referral platforms, community service directories, Ontario 811, virtual care systems, and home care systems.</p>
            <p>The Hub does not replace these systems; it provides a shared coordination access layer that makes ownership, status, and next steps visible.</p>
        </div>
        """
    )
    privacy_panel()


def ai_assistant_page() -> None:
    section_header(
        "AI Coordination Assistant",
        "Mock assistance for summarizing journeys and drafting non-clinical coordination notes.",
    )
    html('<div class="notice-panel"><h3>Coordination support only</h3><p>This assistant does not diagnose, prescribe, or replace clinical judgment.</p></div>')
    patient = patient_selector()
    action = st.selectbox(
        "Select action",
        [
            "Summarize patient journey",
            "Identify missing follow-up",
            "Flag delayed referrals",
            "Draft non-clinical coordination note",
            "Suggest next coordination step",
        ],
    )
    if st.button("Generate coordination note", type="primary"):
        timeline = DATA["timeline"][DATA["timeline"]["patient_id"] == patient["patient_id"]].sort_values("event_date")
        latest = timeline.iloc[-1] if not timeline.empty else None
        identity_label = patient["full_name"] if can_view_full_identity(patient) else patient["coordination_id"]
        log_access(
            "generated mock coordination note",
            patient,
            "AI coordination summary",
            "Non-clinical coordination support",
        )
        note = [
            f"Coordination note for {identity_label}",
            f"Purpose: {action}.",
            f"Current stage: {patient['current_care_stage']}.",
            f"Referral status: {patient['referral_status']}.",
            f"Accountable care manager: {patient['assigned_coordinator']}.",
        ]
        if latest is not None:
            note.append(f"Latest journey event: {latest['event_title']} on {short_date(latest['event_date'])} from {latest['source_system']}.")
        if action == "Identify missing follow-up":
            note.append(f"Missing follow-up or information: {patient['missing_information']}.")
        elif action == "Flag delayed referrals":
            note.append("Delay signal: referral requires escalation." if patient["referral_status"] == "Delayed" else "No delayed referral signal is present in this mock view.")
        elif action == "Draft non-clinical coordination note":
            note.append(f"Draft: Please confirm the next coordination step is '{patient['next_action']}' and update the primary contact when the responsible service responds.")
        elif action == "Suggest next coordination step":
            note.append(f"Suggested coordination step: {patient['next_action']}. This is not a treatment recommendation.")
        else:
            note.append(patient["care_plan_snapshot"])
        content_card("Generated coordination note", "<br>".join(escape(line) for line in note), badge("Mock AI", "blue"))


def patient_status_explanation(status: str) -> str:
    if str(status).lower() == "delayed":
        return "We are currently waiting for the specialist team to review your referral."
    if "progress" in str(status).lower():
        return "Your referral is moving forward and your care manager is tracking the next update."
    if "booked" in str(status).lower():
        return "Your appointment has been booked. Please check your appointments for details."
    return "Your care team is tracking this step and will update you when there is a change."


def patient_friendly_journey(patient: pd.Series) -> list[dict[str, str]]:
    return [
        {
            "icon": "R",
            "date": "May 12, 2026",
            "title": "Referral submitted",
            "text": "Your primary care provider sent your referral to the specialist team.",
            "state": "done",
        },
        {
            "icon": "A",
            "date": "May 16, 2026",
            "title": "Assessment completed",
            "text": "Your assessment information was received and added to your care journey.",
            "state": "done",
        },
        {
            "icon": "C",
            "date": "May 18, 2026",
            "title": "Care manager assigned",
            "text": f"{patient['assigned_coordinator']} has been assigned as your care manager.",
            "state": "done",
        },
        {
            "icon": "S",
            "date": "In progress",
            "title": "Specialist review",
            "text": "We are currently waiting for the specialist team to review your referral.",
            "state": "current",
        },
        {
            "icon": "H",
            "date": "Next step",
            "title": "Home care support",
            "text": "Your care manager will help connect home or community support if it becomes helpful.",
            "state": "next",
        },
    ]


def patient_dashboard_page(patient: pd.Series) -> None:
    caregiver_first = st.session_state.user["name"].split()[0]
    hero_src = image_data_uri(PATIENT_DASHBOARD_HERO_PATH)
    hero_image = f'<img src="{hero_src}" alt="Patient care dashboard">' if hero_src else ""
    html(
        f"""
        <div class="patient-dashboard-hero">
            {hero_image}
            <div class="patient-dashboard-overlay">
                <h1>Good morning, {escape(caregiver_first)} 👋</h1>
                <p>Here's your care coordination overview for today.</p>
            </div>
        </div>
        """
    )

    card1, card2, card3 = st.columns(3, gap="large")
    with card1:
        html(
            f"""
            <div class="patient-summary-card coordinator-card">
                <div>
                    <div class="patient-card-label">Your care manager</div>
                    <h3>{escape(patient['assigned_coordinator'])}</h3>
                    <p>Care Manager / Navigator</p>
                </div>
                <div class="coordinator-avatar">MC</div>
            </div>
            """
        )
        if st.button("Message Maya", key="dashboard-message-maya", width="stretch"):
            st.session_state.pending_nav_page = "Contact my Coordinator"
            st.rerun()
    with card2:
        html(
            f"""
            <div class="patient-summary-card next-step-card">
                <div class="patient-card-label">Next step</div>
                <h3>{escape(recommended_next_step(patient, enriched_appointments(patient['patient_id'])))}</h3>
                <p>Maya has been notified and is following up.</p>
            </div>
            """
        )
        if st.button("View next steps", key="dashboard-view-next-steps", width="stretch"):
            st.session_state.pending_nav_page = "My Referrals"
            st.rerun()
    with card3:
        html(
            f"""
            <div class="patient-summary-card referral-card">
                <div class="patient-status-icon">!</div>
                <div class="patient-card-label">Referral status</div>
                <h3>{escape(patient['referral_status'])}</h3>
                <p>{escape(patient_status_explanation(patient['referral_status']))}</p>
            </div>
            """
        )

    left, right = st.columns([1.05, 0.95], gap="large")
    with left:
        journey_items = []
        for item in patient_friendly_journey(patient):
            journey_items.append(
                f"""
                <div class="patient-journey-row {escape(item['state'])}">
                    <div class="patient-journey-icon">{escape(item['icon'])}</div>
                    <div>
                        <div class="patient-journey-date">{escape(item['date'])}</div>
                        <div class="patient-journey-title">{escape(item['title'])}</div>
                        <div class="patient-journey-text">{escape(item['text'])}</div>
                    </div>
                </div>
                """
            )
        html(
            f"""
            <div class="patient-dashboard-panel">
                <h3>Your care journey</h3>
                {"".join(journey_items)}
            </div>
            """
        )
        with st.popover("View full care journey"):
            st.markdown("### Full care journey")
            st.caption("This is a demo coordination summary, not a full medical record.")
            events = DATA["timeline"][DATA["timeline"]["patient_id"] == patient["patient_id"]].copy()
            render_timeline(events)
    with right:
        actions = [
            ("A", "Check upcoming appointments", "See your scheduled visits and reminders"),
            ("R", "View my referrals", "Track the status of your referrals"),
            ("S", "Explore services", "Find resources and support programs"),
            ("M", "Contact my care team", "Send a message or request a call"),
        ]
        rows = "".join(
            f"""
            <div class="patient-action-row">
                <div class="patient-action-icon">{escape(icon)}</div>
                <div>
                    <strong>{escape(title)}</strong>
                    <p>{escape(text)}</p>
                </div>
                <div class="patient-arrow">›</div>
            </div>
            """
            for icon, title, text in actions
        )
        html(
            f"""
            <div class="patient-dashboard-panel">
                <h3>What you can do</h3>
                {rows}
                <div class="patient-support-box">
                    <div>
                        <strong>Questions about your care?</strong>
                        <p>We're here to help. Contact your care manager anytime.</p>
                        <div class="patient-support-actions"><span>Phone</span><span>Message</span></div>
                    </div>
                    <div class="support-icon">?</div>
                </div>
            </div>
            """
        )
        a1, a2 = st.columns(2)
        with a1:
            if st.button("Appointments", key="dash-action-appointments", width="stretch"):
                st.session_state.pending_nav_page = "My Appointments"
                st.rerun()
            if st.button("Services", key="dash-action-services", width="stretch"):
                st.session_state.pending_nav_page = "Services & Navigation"
                st.rerun()
        with a2:
            if st.button("Referrals", key="dash-action-referrals", width="stretch"):
                st.session_state.pending_nav_page = "My Referrals"
                st.rerun()
            if st.button("Contact team", key="dash-action-contact", width="stretch"):
                st.session_state.pending_nav_page = "Contact my Coordinator"
                st.rerun()
        with st.popover("Request a call"):
            st.markdown("### Request a call")
            st.write(f"{patient['assigned_coordinator']} can call the primary contact listed in your profile.")
            st.info("Mock callback number: 1-877-204-8500")
            st.button("Confirm call request", key="confirm-dashboard-call")

    html(
        """
        <div class="patient-question-card">
            <h3>Questions to ask my care team</h3>
            <p>What is the next appointment? Who should I call if my referral status changes? Are there services that can help with transportation or home support?</p>
        </div>
        """
    )


def plain_status_text(status: str) -> str:
    text = str(status).lower()
    if "delayed" in text:
        return "We are waiting for the specialist team to review this request. Your care manager has received this update and is following up."
    if "requested" in text or "awaiting" in text:
        return "Your appointment is being requested. Maya will update you when the time is confirmed."
    if "confirmed" in text or "booked" in text:
        return "This is confirmed. Please follow any instructions from your care team."
    if "progress" in text or "submitted" in text:
        return "This step is moving forward and your care manager is tracking the next update."
    return "Your care team is tracking this and will update you when there is a change."


def patient_status_badge(status: str) -> str:
    return badge(status, status_kind(status))


def referral_message_interactions(patient: pd.Series, referral: pd.Series, key_prefix: str) -> None:
    manager = patient["assigned_coordinator"]
    with st.popover("Message care manager"):
        st.write(f"To: {manager}, Care Manager")
        topic = st.selectbox(
            "Message topic",
            ["Referral update", "Appointment timing", "Transportation support", "Care team question"],
            key=f"{key_prefix}-message-topic",
        )
        message = st.text_area(
            "Message",
            value=f"Hello {manager}, can you please share the latest update about my {referral['service']} referral?",
            key=f"{key_prefix}-message-text",
        )
        reply_method = st.radio("Preferred reply method", ["Portal message", "Phone call", "Email"], horizontal=True, key=f"{key_prefix}-reply")
        if st.button("Send message", key=f"{key_prefix}-send-message", width="stretch"):
            st.session_state.updates.append(f"Patient message to {manager}: {topic} | {message} | Reply by {reply_method}")
            st.success(f"Message sent to {manager}. Typical reply: 1 business day.")


def referral_update_interaction(patient: pd.Series, referral: pd.Series, key_prefix: str) -> None:
    with st.popover("Request update"):
        st.write(f"Referral: {referral['service']}")
        st.write(f"Current status: {referral['status']}")
        request = st.text_area(
            "What update are you requesting?",
            value="Please let me know what happens next and when I should expect another update.",
            key=f"{key_prefix}-update-request",
        )
        if st.button("Submit update request", key=f"{key_prefix}-submit-update", width="stretch"):
            st.session_state.updates.append(f"Referral update request for {referral['referral_id']}: {request}")
            st.success("Update request sent. Your care manager has been notified.")


def referral_detail_interaction(patient: pd.Series, referral: pd.Series, key_prefix: str) -> None:
    with st.popover("View details"):
        st.write(f"Referral submitted: {display_date(referral['submitted_date'])}")
        st.write(f"Current status: {referral['status']}")
        st.write(f"Responsible team: {referral['owner']}")
        st.write(f"Expected next step: {referral['next_step']}")
        st.write(f"Care manager follow-up owner: {patient['assigned_coordinator']}")
        st.info(plain_status_text(referral["status"]))


def referral_next_step_interaction(patient: pd.Series, referral: pd.Series, key_prefix: str) -> None:
    with st.popover("Next step"):
        st.write("What happens next")
        st.write(referral["next_step"])
        st.write(f"Who is responsible: {referral['owner']}")
        st.write("What you can do: Keep your contact information available and message your care manager if plans change.")
        st.write(f"When to expect an update: {patient['assigned_coordinator']} will contact you when the next step is confirmed.")


def referral_question_interaction(patient: pd.Series, referral: pd.Series, key_prefix: str) -> None:
    with st.popover("Ask about this"):
        question = st.text_area(
            "Question",
            value=f"Can you share an update about my {referral['service']} referral?",
            key=f"{key_prefix}-question",
        )
        if st.button("Send referral question", key=f"{key_prefix}-send-question", width="stretch"):
            st.session_state.updates.append(f"Referral question for {referral['referral_id']}: {question}")
            st.success(f"Question sent to {patient['assigned_coordinator']}.")


def patient_appointments_page(patient: pd.Series, patient_id: str) -> None:
    section_header("My Appointments", "Upcoming visits and check-ins, shown in plain language.")
    appointments = enriched_appointments(patient_id)
    next_appt = appointments.iloc[0] if not appointments.empty else None

    top_left, top_right = st.columns([1.05, 0.95], gap="large")
    with top_left:
        if next_appt is not None:
            next_type = row_value(next_appt, "appointment_type", "Appointment")
            next_status = row_value(next_appt, "status", "Requested")
            next_time = row_value(next_appt, "appointment_time", "Time pending")
            next_location = row_value(next_appt, "location", "To be confirmed")
            next_owner = row_value(next_appt, "follow_up_owner", patient["assigned_coordinator"])
            next_after = row_value(next_appt, "next_step_after_appointment", "Confirm the next coordination step after the appointment.")
            html(
                f"""
                <div class="patient-feature-card appointment-feature-card">
                    <div class="patient-card-label">Next appointment</div>
                    <h2>{escape(next_type)}</h2>
                    <p>{escape(display_date(next_appt['appointment_date']))} at {escape(next_time)} | {escape(next_location)}</p>
                    <div>{patient_status_badge(next_status)}</div>
                    <p>{escape(plain_status_text(next_status))}</p>
                    <p><strong>Follow-up owner:</strong> {escape(next_owner)}</p>
                    <p><strong>After this:</strong> {escape(next_after)}</p>
                    <p><strong>Shared visibility:</strong> {escape(patient['assigned_coordinator'])} has this appointment update.</p>
                </div>
                """
            )
        else:
            html(
                """
                <div class="patient-feature-card appointment-feature-card">
                    <div class="patient-card-label">Next appointment</div>
                    <h2>No appointments scheduled</h2>
                    <p>Your care manager will contact you when a visit or check-in is added.</p>
                </div>
                """
            )
    with top_right:
        html(
            f"""
            <div class="patient-dashboard-panel patient-mini-panel">
                <h3>Need help with an appointment?</h3>
                <p>Your care manager can help with timing, virtual visit instructions, transportation questions, and who to contact if plans change.</p>
                <div class="patient-support-actions"><span>Message {escape(patient['assigned_coordinator'].split()[0])}</span><span>Request a call</span></div>
            </div>
            <div class="patient-dashboard-panel patient-mini-panel">
                <h3>Before your visit</h3>
                <ul class="patient-check-list">
                    <li>Write down questions you want to ask.</li>
                    <li>Confirm whether the visit is in person, phone, or virtual.</li>
                    <li>Tell your care manager if transportation is a concern.</li>
                </ul>
            </div>
            """
        )

    st.markdown("### Upcoming appointments")
    if appointments.empty:
        html('<div class="patient-dashboard-panel"><p class="muted">No upcoming appointments are listed yet.</p></div>')
    else:
        for _, appt in appointments.iterrows():
            appt_type = row_value(appt, "appointment_type", "Appointment")
            appt_status = row_value(appt, "status", "Requested")
            appt_time = row_value(appt, "appointment_time", "Time pending")
            appt_location = row_value(appt, "location", "To be confirmed")
            appt_owner = row_value(appt, "follow_up_owner", patient["assigned_coordinator"])
            appt_after = row_value(appt, "next_step_after_appointment", "Confirm the next coordination step after the appointment.")
            appt_notified = row_value(appt, "patient_notified", "No")
            html(
                f"""
                <div class="patient-list-card">
                    <div class="patient-date-tile">
                        <span>{escape(pd.to_datetime(appt['appointment_date']).strftime('%b'))}</span>
                        <strong>{pd.to_datetime(appt['appointment_date']).day}</strong>
                    </div>
                    <div>
                        <h3>{escape(appt_type)}</h3>
                        <p>{escape(appt_time)} | {escape(appt_location)}</p>
                        <p>{escape(plain_status_text(appt_status))}</p>
                        <p><strong>Follow-up owner:</strong> {escape(appt_owner)}</p>
                        <p><strong>After this:</strong> {escape(appt_after)}</p>
                        <p><strong>Notification:</strong> {escape(appt_notified)}</p>
                        <div>{patient_status_badge(appt_status)}</div>
                    </div>
                    <div class="patient-list-actions">
                        <span>Details below</span>
                    </div>
                </div>
                """
            )
            a, b = st.columns([0.5, 0.5])
            with a:
                with st.popover(f"View details: {appt_type}"):
                    st.write(f"Date: {display_date(appt['appointment_date'])}")
                    st.write(f"Time: {appt_time}")
                    st.write(f"Location: {appt_location}")
                    st.write(f"Status: {appt_status}")
                    st.write(f"Follow-up owner: {appt_owner}")
                    st.write(f"Next step after appointment: {appt_after}")
                    st.write(f"Patient notified: {appt_notified}")
                    st.info(plain_status_text(appt_status))
            with b:
                with st.popover(f"Ask about: {appt_type}"):
                    st.text_area("Question", value=f"Can you help me understand the next step for my {appt_type}?", key=f"appt-question-{appt_type}")
                    if st.button("Send appointment question", key=f"appt-send-{appt_type}"):
                        st.success("Mock appointment question sent.")


def patient_referrals_page(patient: pd.Series, patient_id: str) -> None:
    section_header("My Referrals", "Track where each referral is and what happens next.")
    referrals = DATA["referrals"][DATA["referrals"]["patient_id"] == patient_id].sort_values("submitted_date").copy()
    active = referrals.iloc[0] if not referrals.empty else None

    if active is not None:
        html(
            f"""
            <div class="patient-feature-card referral-feature-card">
                <div class="patient-card-label">Current referral</div>
                <h2>{escape(active['service'])}</h2>
                <p>Submitted {escape(display_date(active['submitted_date']))}</p>
                <div>{patient_status_badge(active['status'])}</div>
                <p>{escape(plain_status_text(active['status']))}</p>
                <p><strong>Shared visibility:</strong> Your care manager has received this referral update.</p>
            </div>
            """
        )
    else:
        html(
            """
            <div class="patient-feature-card referral-feature-card">
                <div class="patient-card-label">Current referral</div>
                <h2>No referrals listed</h2>
                <p>Your care manager will add updates here when a referral is created.</p>
            </div>
            """
        )

    left, right = st.columns([1.05, 0.95], gap="large")
    with left:
        steps = [
            ("1", "Referral sent", "Your referral was sent to the service team.", "done"),
            ("2", "Under review", "The service team is reviewing the request.", "current"),
            ("3", "Booking window", "Your care manager is asking when you should expect a booking update.", "next"),
            ("4", "Next update", "You will be contacted when there is a confirmed next step.", "next"),
        ]
        html(
            f"""
            <div class="patient-dashboard-panel">
                <h3>Referral progress</h3>
                {"".join(f'<div class="patient-journey-row {escape(state)}"><div class="patient-journey-icon">{escape(icon)}</div><div><div class="patient-journey-title">{escape(title)}</div><div class="patient-journey-text">{escape(text)}</div></div></div>' for icon, title, text, state in steps)}
            </div>
            """
        )
    with right:
        next_step = active["next_step"] if active is not None else "Your care manager will contact you when there is an update."
        html(
            f"""
            <div class="patient-dashboard-panel">
                <h3>What happens next</h3>
                <p>{escape(next_step)}</p>
                <div class="patient-support-box">
                    <div>
                        <strong>Questions about this referral?</strong>
                        <p>{escape(patient['assigned_coordinator'])} has been notified and is following up.</p>
                    </div>
                    <div class="support-icon">R</div>
                </div>
            </div>
            """
        )
        if active is not None:
            action_a, action_b = st.columns(2)
            with action_a:
                referral_message_interactions(patient, active, "active-referral")
            with action_b:
                referral_update_interaction(patient, active, "active-referral")

    st.markdown("### Referral list")
    if referrals.empty:
        html('<div class="patient-dashboard-panel"><p class="muted">No referrals are listed yet.</p></div>')
    else:
        for _, referral in referrals.iterrows():
            html(
                f"""
                <div class="patient-list-card">
                    <div class="patient-action-icon">R</div>
                    <div>
                        <h3>{escape(referral['service'])}</h3>
                        <p>Submitted {escape(display_date(referral['submitted_date']))}</p>
                        <p>{escape(plain_status_text(referral['status']))}</p>
                        <p><strong>Shared visibility:</strong> {escape(patient['assigned_coordinator'])} has this update.</p>
                        <div>{patient_status_badge(referral['status'])}</div>
                    </div>
                    <div class="patient-list-actions">
                        <span>Actions below</span>
                    </div>
                </div>
                """
            )
            a, b, c = st.columns(3)
            with a:
                referral_detail_interaction(patient, referral, f"referral-{referral['referral_id']}")
            with b:
                referral_next_step_interaction(patient, referral, f"referral-{referral['referral_id']}")
            with c:
                referral_question_interaction(patient, referral, f"referral-{referral['referral_id']}")
            d, e = st.columns(2)
            with d:
                referral_message_interactions(patient, referral, f"referral-{referral['referral_id']}")
            with e:
                referral_update_interaction(patient, referral, f"referral-{referral['referral_id']}")


def patient_contact_page(patient: pd.Series) -> None:
    coordinator_first = patient["assigned_coordinator"].split()[0]
    section_header("Contact my Coordinator", f"Send a message to {patient['assigned_coordinator']} or request a call.")
    top_left, top_right = st.columns([0.95, 1.05], gap="large")
    with top_left:
        html(
            f"""
            <div class="patient-feature-card contact-feature-card">
                <div class="patient-card-label">Your care manager</div>
                <div class="contact-profile-row">
                    <div class="coordinator-avatar">MC</div>
                    <div>
                        <h2>{escape(patient['assigned_coordinator'])}</h2>
                        <p>Care Manager / Navigator</p>
                    </div>
                </div>
                <p>Maya can help with referral updates, appointment questions, service navigation, and who to contact next.</p>
                <div class="patient-support-actions"><span>Typical reply: 1 business day</span><span>Call: 1-877-204-8500</span></div>
            </div>
            """
        )
        with st.popover("Request a call from Maya"):
            st.markdown("### Request a callback")
            st.write("This creates a mock callback request for the demo.")
            st.text_input("Best phone number", value=patient["primary_phone"])
            st.selectbox("Best time", ["Morning", "Afternoon", "Evening"])
            if st.button("Confirm callback request"):
                st.success("Mock callback request sent to Maya Chen.")
        html(
            """
            <div class="patient-dashboard-panel patient-mini-panel">
                <h3>When to call urgent services</h3>
                <p>This message tool is for coordination questions. If you feel this is urgent or unsafe, call your care team directly or local emergency services.</p>
            </div>
            """
        )
    with top_right:
        html('<div class="patient-dashboard-panel"><h3>Send a message</h3><p class="muted">Choose a topic so your care manager can route the request quickly.</p></div>')
        topic = st.selectbox(
            "Message topic",
            ["Referral update", "Appointment question", "Home or community support", "Transportation help", "Other coordination question"],
        )
        st.text_area(
            "Message",
            value=f"Hello {patient['assigned_coordinator']}, I would like an update on the next step.",
            height=150,
        )
        contact_method = st.radio("Preferred reply", ["Message me here", "Call me", "Email me"], horizontal=True)
        if st.button("Send message", type="primary"):
            st.success(f"Mock message sent to {coordinator_first}. Topic: {topic}. Preferred reply: {contact_method}.")

    st.markdown("### Common reasons to message")
    quick_cards = [
        ("Referral update", "Ask where your referral is and when to expect the next update."),
        ("Appointment question", "Ask about date, location, virtual visit instructions, or reminders."),
        ("Services and support", "Ask about home care, transportation, social support, or caregiver resources."),
    ]
    cols = st.columns(3)
    for col, (title, text) in zip(cols, quick_cards):
        with col:
            html(f'<div class="patient-quick-card"><h3>{escape(title)}</h3><p>{escape(text)}</p></div>')

    html(
        """
        <div class="patient-dashboard-panel">
            <h3>Conversation with Maya</h3>
            <div class="patient-message-row"><strong>You</strong><span>Asked for a referral status update.</span><em>Today</em></div>
            <div class="patient-message-row"><strong>Maya Chen</strong><span>Shared that the specialist team is reviewing the referral and that she will request an expected booking window.</span><em>Yesterday</em></div>
            <div class="patient-message-row"><strong>Maya Chen</strong><span>Confirmed she is your main navigation contact for referral and service questions.</span><em>May 28</em></div>
        </div>
        """
    )


def patient_information_page(patient: pd.Series) -> None:
    section_header("My Information", "Review basic coordination information and request changes to non-medical details.")
    left, right = st.columns([1.05, 0.95], gap="large")
    with left:
        html(
            f"""
            <div class="patient-feature-card">
                <div class="patient-card-label">Profile summary</div>
                <h2>{escape(patient['full_name'])}</h2>
                <p>{badge(patient['consent_flags'], status_kind(patient['consent_flags']))} {badge('Coordination profile', 'blue')}</p>
                <p><strong>Preferred name:</strong> {escape(patient['preferred_name'])}</p>
                <p><strong>Primary contact:</strong> {escape(patient['primary_contact'])}</p>
                <p><strong>Phone:</strong> {escape(patient['primary_phone'])}</p>
                <p><strong>Community zone:</strong> {escape(patient['community_zone'])}</p>
            </div>
            """
        )
        with st.expander("Request a basic information change"):
            st.text_input("Preferred name", value=patient["preferred_name"])
            st.text_input("Best contact phone", value=patient["primary_phone"])
            st.text_area("What should your care manager update?", placeholder="Example: Please update my caregiver phone number.")
            if st.button("Send change request", type="primary"):
                st.success("Mock request sent to your care manager for review.")
    with right:
        html(
            """
            <div class="patient-dashboard-panel">
                <h3>What can be changed here?</h3>
                <ul class="patient-check-list">
                    <li>Preferred name</li>
                    <li>Contact preference</li>
                    <li>Caregiver contact details</li>
                    <li>Accessibility or transportation notes</li>
                </ul>
            </div>
            <div class="patient-dashboard-panel">
                <h3>Medical information</h3>
                <p class="muted">Medical record changes are not made in this hub. Your existing care systems remain the source of truth.</p>
            </div>
            """
        )


def patient_services_page(patient: pd.Series) -> None:
    section_header("Services & Navigation", "Find nearby services and support options connected to your care journey.")
    services = DATA["services"].copy()
    map_points = pd.DataFrame(
        [
            {"service": "Southlake Regional Health Centre", "lat": 44.0592, "lon": -79.4526},
            {"service": "Heart failure clinic", "lat": 44.0612, "lon": -79.4563},
            {"service": "Community home care intake", "lat": 44.0488, "lon": -79.4801},
            {"service": "Transportation support hub", "lat": 44.0667, "lon": -79.4304},
        ]
    )
    left, right = st.columns([0.95, 1.05], gap="large")
    with left:
        html(
            f"""
            <div class="patient-feature-card">
                <div class="patient-card-label">Recommended for you</div>
                <h2>{escape(patient['service_need'])}</h2>
                <p>Your care manager can help you understand which services may fit your current care journey.</p>
                <div>{badge(patient['referral_status'], status_kind(patient['referral_status']))}{badge(patient['assigned_coordinator'], 'blue')}</div>
            </div>
            """
        )
        support_type = st.selectbox("Filter services", ["All services", "Clinical", "Home & community", "Social support", "Transportation"])
    with right:
        html('<div class="patient-dashboard-panel"><h3>Service map</h3><p class="muted">Approximate demo locations around Southlake. No real referral is submitted from this patient view.</p></div>')
        st.map(map_points.rename(columns={"lat": "latitude", "lon": "longitude"}), latitude="latitude", longitude="longitude", size=80)

    for _, service in services.iterrows():
        if support_type != "All services":
            service_text = f"{service['service_type']} {service['service']} {service['contact_pathway']}".lower()
            if support_type == "Clinical" and "clinical" not in service_text and "clinic" not in service_text and "hospital" not in service_text:
                continue
            if support_type == "Home & community" and "home" not in service_text and "community" not in service_text:
                continue
            if support_type == "Social support" and "social" not in service_text and "mental" not in service_text:
                continue
            if support_type == "Transportation" and "transport" not in service_text:
                continue
        html(
            f"""
            <div class="service-card">
                <h3>{escape(service['service'])}</h3>
                <p>{badge(service['service_type'], 'teal')} {badge(service['availability_status'], status_kind(service['availability_status']))}</p>
                <p><strong>Best fit:</strong> {escape(service['best_fit_segment'])}</p>
                <p><strong>How to access:</strong> Ask your care manager about {escape(service['contact_pathway'])}.</p>
                <p><strong>Availability:</strong> {escape(service['average_wait'])}</p>
            </div>
            """
        )
        with st.popover(f"Ask about {service['service']}"):
            st.write(f"Send a mock question to {patient['assigned_coordinator']} about {service['service']}.")
            st.text_area("Question", value=f"Can you tell me whether {service['service']} is available for my care journey?", key=f"service-question-{service['service']}")
            if st.button("Send service question", key=f"service-send-{service['service']}"):
                st.success("Mock service question sent.")


def protected_care_team(patient_id: str) -> pd.DataFrame:
    team = DATA["care_team"][DATA["care_team"]["patient_id"] == patient_id].copy()
    team["role"] = team["role"].replace({"Care Coordinator": "Care Manager / Navigator"})
    patient = st.session_state.patients_state[st.session_state.patients_state["patient_id"] == patient_id].iloc[0]
    if not can_view_full_identity(patient) and st.session_state.user["role"] != "Patient / Caregiver":
        team["name"] = team["role"].where(team["role"].ne("Primary caregiver"), "Caregiver contact protected")
        team["contact"] = team["contact"].where(team["organization"].ne("Family"), "Protected")
    return team


def selected_coordination_record(purpose: str, data_category: str) -> pd.Series:
    patient = patient_selector()
    log_access("viewed " + purpose.lower(), patient, data_category, purpose)
    return patient


def render_clinician_patient_detail() -> None:
    section_header("Patient Detail Page", "Coordination profile for the selected record. Full identity remains protected unless role access permits it.")
    minimum_necessary_note()
    patient = selected_coordination_record("Specialist coordination profile", "Minimum necessary coordination profile")
    identity_text = patient["full_name"] if can_view_full_identity(patient) else "Name hidden due to role-based access"
    html(
        f"""
        <div class="patient-header">
            <h2>{escape(patient['coordination_id'])}</h2>
            <div>
                {badge(patient['segment'], segment_kind(patient['segment']))}
                {badge(patient['risk_level'] + ' risk', risk_kind(patient['risk_level']))}
                {badge(patient['referral_status'], status_kind(patient['referral_status']))}
                {badge(patient['consent_flags'], status_kind(patient['consent_flags']))}
            </div>
            <p><strong>Identity:</strong> {escape(identity_text)}</p>
            <p><strong>Assigned care manager:</strong> {escape(patient['assigned_coordinator'])}</p>
        </div>
        """
    )
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        metric_card("Current Stage", patient["current_care_stage"], patient["current_status"])
    with c2:
        metric_card("Referral Status", patient["referral_status"], "Specialist coordination signal")
    with c3:
        metric_card("Care Manager", patient["assigned_coordinator"], "Contact pathway")
    with c4:
        metric_card("Service Need", patient["service_need"], patient["community_zone"])

    left, right = st.columns([1.1, 0.9], gap="large")
    with left:
        st.markdown("### Care Team")
        team = protected_care_team(patient["patient_id"])
        st.dataframe(team[["name", "role", "organization", "contact"]], width="stretch", hide_index=True)
    with right:
        st.markdown("### Key Coordination Information")
        content_card("Next action", escape(patient["next_action"]), badge("Coordination only", "blue"))
        content_card("Coordination gap", escape(patient["missing_information"]), badge("Follow-up needed", "amber"))


def render_clinician_timeline() -> None:
    section_header("Patient Journey Timeline", "Expanded coordination timeline for the selected record.")
    minimum_necessary_note()
    patient = selected_coordination_record("Patient journey timeline", "Care journey timeline")
    html(
        f"""
        <div class="patient-header">
            <h2>{escape(patient['coordination_id'])}</h2>
            <div>{badge(patient['segment'], segment_kind(patient['segment']))}{badge(patient['referral_status'], status_kind(patient['referral_status']))}{badge(patient['consent_flags'], status_kind(patient['consent_flags']))}</div>
            <p><strong>Focus:</strong> Timeline of referral, assessment, coordination, service, and follow-up events.</p>
        </div>
        """
    )
    events = DATA["timeline"][DATA["timeline"]["patient_id"] == patient["patient_id"]].copy()
    render_timeline(events)
    timeline_table = events.sort_values("event_date")[["event_date", "event_type", "event_title", "source_system", "owner", "next_step", "event_detail"]].copy()
    timeline_table["event_date"] = timeline_table["event_date"].dt.strftime("%Y-%m-%d")
    st.markdown("### Timeline Details")
    st.dataframe(timeline_table, width="stretch", hide_index=True)


def render_clinician_referral_status() -> None:
    section_header("Referral Status", "Referral tracker for specialist coordination and intake follow-up.")
    minimum_necessary_note()
    patient = selected_coordination_record("Referral status", "Referral coordination")
    referrals = DATA["referrals"][DATA["referrals"]["patient_id"] == patient["patient_id"]].copy()
    c1, c2, c3 = st.columns(3)
    with c1:
        metric_card("Coordination ID", patient["coordination_id"], "Identity protected")
    with c2:
        metric_card("Referral Status", patient["referral_status"], patient["current_status"])
    with c3:
        metric_card("Care Manager", patient["assigned_coordinator"], "Primary contact pathway")
    st.markdown("### Referral Tracker")
    if referrals.empty:
        st.info("No referral records are available for this coordination record.")
    else:
        referrals["submitted_date"] = referrals["submitted_date"].dt.strftime("%Y-%m-%d")
        st.dataframe(referrals[["coordination_id", "service", "submitted_date", "status", "owner", "next_step"]], width="stretch", hide_index=True)
    content_card("Specialist intake focus", escape(patient["next_action"]), badge("Next coordination action", "blue"))


def render_clinician_care_plan() -> None:
    section_header("Care Plan Snapshot", "Coordination-relevant care plan summary, ownership, and next actions. Not a full medical record.")
    minimum_necessary_note()
    patient = selected_coordination_record("Care plan snapshot", "Care plan coordination summary")
    tasks = st.session_state.tasks_state[st.session_state.tasks_state["patient_id"] == patient["patient_id"]].copy()
    left, right = st.columns([1.05, 0.95], gap="large")
    with left:
        content_card("Coordination summary", escape(patient["care_plan_snapshot"]), badge("Not full medical record", "blue"))
        content_card("Clinical coordination note", escape(patient["current_status"]), badge("Minimum necessary", "teal"))
    with right:
        content_card("Next action", escape(patient["next_action"]), badge("Action required", status_kind(patient["referral_status"])))
        content_card("Ownership", f"Care manager: {escape(patient['assigned_coordinator'])}<br>Referral owner: {escape(patient['connected_service'])}", badge("Accountability", "blue"))
    st.markdown("### Active Coordination Tasks")
    if tasks.empty:
        st.info("No active coordination tasks are listed for this record.")
    else:
        tasks["due_date"] = tasks["due_date"].dt.strftime("%Y-%m-%d")
        st.dataframe(tasks[["coordination_id", "priority", "task_type", "owner", "due_date", "status", "next_step"]], width="stretch", hide_index=True)


def render_community_referral_updates() -> None:
    section_header("Referral Updates", "Service-specific referral status for records connected to your organization.")
    minimum_necessary_note()
    patient = selected_coordination_record("Community referral updates", "Service referral status")
    referrals = DATA["referrals"][DATA["referrals"]["patient_id"] == patient["patient_id"]].copy()
    tasks = st.session_state.tasks_state[st.session_state.tasks_state["patient_id"] == patient["patient_id"]].copy()
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        metric_card("Coordination ID", patient["coordination_id"], "Identity protected")
    with c2:
        metric_card("Service Need", patient["service_need"], patient["connected_service"])
    with c3:
        metric_card("Status", patient["referral_status"], patient["current_status"])
    with c4:
        metric_card("Care Manager", patient["assigned_coordinator"], "Contact pathway")
    st.markdown("### Service Referral Status")
    if referrals.empty:
        st.info("No referral updates are available for this coordination record.")
    else:
        referrals["submitted_date"] = referrals["submitted_date"].dt.strftime("%Y-%m-%d")
        st.dataframe(referrals[["coordination_id", "service", "submitted_date", "status", "owner", "next_step"]], width="stretch", hide_index=True)
    st.markdown("### Service Actions")
    if tasks.empty:
        st.info("No service actions are listed for this coordination record.")
    else:
        tasks["due_date"] = tasks["due_date"].dt.strftime("%Y-%m-%d")
        st.dataframe(tasks[["coordination_id", "task_type", "owner", "due_date", "status", "next_step"]], width="stretch", hide_index=True)


def render_community_journey_snapshot() -> None:
    section_header("Patient Journey Snapshot", "Simplified journey view for the selected referred record.")
    minimum_necessary_note()
    patient = selected_coordination_record("Community journey snapshot", "Service journey snapshot")
    html(
        f"""
        <div class="patient-header">
            <h2>{escape(patient['coordination_id'])}</h2>
            <div>{badge(patient['service_need'], 'teal')}{badge(patient['referral_status'], status_kind(patient['referral_status']))}{badge(patient['consent_flags'], status_kind(patient['consent_flags']))}</div>
            <p><strong>Current status:</strong> {escape(patient['current_status'])}</p>
            <p><strong>Next action:</strong> {escape(patient['next_action'])}</p>
        </div>
        """
    )
    events = DATA["timeline"][DATA["timeline"]["patient_id"] == patient["patient_id"]]
    render_timeline(events)


def render_admin_overview() -> None:
    section_header("Full Overview Dashboard", "System-wide coordination priorities, bottlenecks, and activity signals.")
    overview_dashboard(admin=True)


def render_admin_population_segmentation() -> None:
    section_header("Population Segmentation", "Segment distribution, risk mix, and care manager assignment gaps by population.")
    patients = st.session_state.patients_state.copy()
    left, right = st.columns([0.92, 1.08], gap="large")
    with left:
        donut_chart(patients)
    with right:
        population_distribution(patients)

    st.markdown("### Segment Breakdown")
    segment_rows = []
    for segment, group in patients.groupby("segment"):
        segment_rows.append(
            {
                "Segment": segment,
                "Patients": len(group),
                "High / Critical Risk": int(group["risk_level"].isin(["High", "Critical"]).sum()),
                "Delayed Referrals": int(group["referral_status"].eq("Delayed").sum()),
                "Missing Care Manager": int(group["assigned_coordinator"].eq("Unassigned").sum()),
            }
        )
    st.dataframe(pd.DataFrame(segment_rows), width="stretch", hide_index=True)

    st.markdown("### Risk Mix by Segment")
    risk_mix = patients.pivot_table(index="segment", columns="risk_level", values="patient_id", aggfunc="count", fill_value=0).reset_index()
    st.dataframe(risk_mix, width="stretch", hide_index=True)

    st.markdown("### Care Manager Assignment Gaps")
    gap_rows = (
        patients.assign(assignment_status=patients["assigned_coordinator"].where(patients["assigned_coordinator"].ne("Unassigned"), "Missing care manager"))
        .groupby(["segment", "assignment_status"])
        .size()
        .reset_index(name="Records")
    )
    st.dataframe(gap_rows, width="stretch", hide_index=True)


def patient_portal_page(page: str) -> None:
    patient = visible_patients().iloc[0]
    patient_id = patient["patient_id"]
    if page == "My Care Journey":
        patient_dashboard_page(patient)
    elif page == "My Information":
        patient_information_page(patient)
    elif page == "My Appointments":
        patient_appointments_page(patient, patient_id)
    elif page == "My Referrals":
        patient_referrals_page(patient, patient_id)
    elif page == "My Care Team":
        section_header("My Care Team", "People and services involved in helping coordinate care.")
        team = DATA["care_team"][DATA["care_team"]["patient_id"] == patient_id].copy()
        team["role"] = team["role"].replace({"Care Coordinator": "Care Manager / Navigator"})
        for _, member in team.iterrows():
            html(
                f"""
                <div class="patient-list-card">
                    <div class="patient-action-icon">{escape(''.join(part[0] for part in str(member['name']).split()[:2]).upper())}</div>
                    <div>
                        <h3>{escape(member['name'])}</h3>
                        <p><strong>{escape(member['role'])}</strong> | {escape(member['organization'])}</p>
                        <p>{escape(member['contact'])}</p>
                    </div>
                    <div class="patient-list-actions"><span>Details below</span></div>
                </div>
                """
            )
            with st.expander(f"About {member['name']}"):
                st.write(f"{member['name']} is listed as {member['role']} for this coordination journey.")
                st.write("For urgent medical concerns, contact your clinical care team or emergency services directly.")
    elif page == "Services & Navigation":
        patient_services_page(patient)
    else:
        patient_contact_page(patient)


def clinician_page(page: str) -> None:
    if page == "Patient Registry":
        registry_page()
    elif page == "Patient Detail Page":
        render_clinician_patient_detail()
    elif page == "Patient Journey Timeline":
        render_clinician_timeline()
    elif page == "Referral Status":
        render_clinician_referral_status()
    else:
        render_clinician_care_plan()


def community_page(page: str) -> None:
    if page == "Assigned Patients":
        registry_page()
    elif page == "Service Navigation":
        service_navigation_page()
    elif page == "Referral Updates":
        render_community_referral_updates()
    else:
        render_community_journey_snapshot()


def admin_page(page: str) -> None:
    if page == "Full Overview Dashboard":
        render_admin_overview()
    elif page == "Population Segmentation":
        render_admin_population_segmentation()
    elif page == "Interoperability / Privacy":
        interoperability_privacy_page()
    elif page == "Audit Log":
        section_header("Audit Log", "Mock governance trail showing who viewed or updated coordination data.")
        logs = st.session_state.audit_logs_state.copy()
        logs["timestamp"] = logs["timestamp"].dt.strftime("%Y-%m-%d %H:%M")
        st.dataframe(
            logs[
                [
                    "timestamp",
                    "user",
                    "role",
                    "organization",
                    "action",
                    "coordination_id",
                    "data_category_accessed",
                    "purpose",
                ]
            ],
            width="stretch",
            hide_index=True,
        )
    else:
        section_header("System Configuration", "Prototype controls for role access, consent, and data sharing rules.")
        st.dataframe(
            pd.DataFrame(
                [
                    {"Setting": "Role-based access", "Status": "Enabled in prototype", "Owner": "System Admin"},
                    {"Setting": "Consent-based sharing", "Status": "Mock consent flags", "Owner": "Privacy office"},
                    {"Setting": "Audit trail", "Status": "Mock access log", "Owner": "Information governance"},
                    {"Setting": "Source system links", "Status": "Reference only", "Owner": "Integration team"},
                ]
            ),
            width="stretch",
            hide_index=True,
        )


def main() -> None:
    if not st.session_state.authenticated:
        auth_gate()
        return

    page = role_shell()
    role = st.session_state.user["role"]
    if role == "Patient / Caregiver":
        patient_portal_page(page)
    elif role == "Care Coordinator":
        if page == "Overview Dashboard":
            overview_dashboard()
        elif page == "Patient Registry":
            registry_page()
        elif page == "Patient Detail Page":
            patient_detail_page()
        elif page == "Coordination Tasks":
            coordination_tasks_page()
        elif page == "Service Navigation":
            service_navigation_page()
        else:
            ai_assistant_page()
    elif role == "Clinician / Specialist":
        clinician_page(page)
    elif role == "Community Provider":
        community_page(page)
    else:
        admin_page(page)


if __name__ == "__main__":
    main()
