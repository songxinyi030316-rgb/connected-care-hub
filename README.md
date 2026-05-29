# Connected Care Hub

A local Streamlit prototype for Southlake IDIS Sprint 2.

Connected Care Hub is a secure coordination and navigation layer for Advanced Care Segment 3A and palliative care populations. It sits above existing systems such as Epic, referral systems, virtual care, community clinics, home care, and patient portals.

It is not an EMR replacement and does not provide diagnosis, prescribing, or clinical treatment decisions.

## Run Locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Then open:

```text
http://localhost:8501
```

## Demo Credentials

All demo users use password:

```text
demo123
```

Roles:

- Patient / Caregiver: `patient.demo@connectedcare.ca`
- Care Coordinator: `maya.chen@connectedcare.ca`
- Clinician / Specialist: `specialist.demo@connectedcare.ca`
- Community Provider: `community.demo@connectedcare.ca`
- System Admin: `admin.demo@connectedcare.ca`

## Prototype Scope

- Separate Patient & Caregiver Portal and Healthcare Workforce Portal entry flows
- Dedicated patient and workforce mock login screens
- Role-based access control
- Patient / caregiver portal
- Care coordinator dashboard, registry, detail view, tasks, service navigation, and AI coordination assistant
- Clinician and community provider limited views
- Admin dashboard, privacy page, configuration view, and audit log
- Mock data for users, patients, referrals, tasks, services, appointments, care teams, timeline events, and audit logs
- Presentation-ready healthcare SaaS styling with a local Streamlit theme

## File Structure

- `app.py`: main Streamlit entry point
- `data.py`: realistic mock data only
- `components.py`: reusable UI helpers
- `styles.py`: healthcare SaaS styling
- `.streamlit/config.toml`: Streamlit theme colors
- `assets/hero/`: landing, login, and dashboard hero images
- `requirements.txt`: local dependencies

## Privacy Framing

The prototype reinforces that existing systems remain the source of truth. The hub displays minimum necessary coordination data, uses role-based access, assumes consent-based sharing controls, and captures every view or update in an audit trail.
