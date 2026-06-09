from __future__ import annotations

from pathlib import Path

import pandas as pd


DATA_DIR = Path(__file__).parent / "data"


USERS = [
    {
        "email": "patient.demo@connectedcare.ca",
        "password": "demo123",
        "role": "Patient / Caregiver",
        "name": "Elise Grant",
        "patient_id": "P-1001",
        "site": "Patient portal",
    },
    {
        "email": "maya.chen@connectedcare.ca",
        "password": "demo123",
        "role": "Care Coordinator",
        "name": "Maya Chen",
        "coordinator": "Maya Chen",
        "site": "Southlake navigation",
    },
    {
        "email": "specialist.demo@connectedcare.ca",
        "password": "demo123",
        "role": "Clinician / Specialist",
        "name": "Dr. Priya Nair",
        "site": "Heart failure clinic",
    },
    {
        "email": "community.demo@connectedcare.ca",
        "password": "demo123",
        "role": "Community Provider",
        "name": "Jordan Brooks",
        "site": "Home care",
    },
    {
        "email": "admin.demo@connectedcare.ca",
        "password": "demo123",
        "role": "System Admin",
        "name": "System Admin",
        "site": "Southlake IDIS",
    },
]


PATIENTS = [
    {
        "patient_id": "P-1001",
        "patient_name": "Amelia Grant",
        "preferred_name": "Amelia",
        "age": 78,
        "segment": "3A",
        "risk_level": "Critical",
        "assigned_coordinator": "Maya Chen",
        "current_status": "Referral delayed",
        "last_interaction": "2026-05-24",
        "next_action": "Escalate cardiology referral and update family",
        "referral_status": "Delayed",
        "current_care_stage": "Referral to specialist review",
        "primary_contact": "Elise Grant, daughter",
        "primary_phone": "905-555-0134",
        "primary_email": "elise.grant@example.com",
        "community_zone": "Newmarket",
        "service_need": "Heart failure clinic",
        "connected_service": "Heart failure clinic",
        "site": "Heart failure clinic",
        "consent_status": "Consent confirmed",
        "care_plan_snapshot": "Coordination focus is referral escalation, virtual visit readiness, and clear family communication.",
        "recent_interaction": "Family called to ask when specialist appointment will be booked.",
        "missing_information": "Specialist intake response and expected appointment window.",
    },
    {
        "patient_id": "P-1002",
        "patient_name": "Robert Singh",
        "preferred_name": "Robert",
        "age": 84,
        "segment": "Palliative",
        "risk_level": "High",
        "assigned_coordinator": "Jonah Patel",
        "current_status": "Home care active",
        "last_interaction": "2026-05-27",
        "next_action": "Confirm weekend nursing coverage",
        "referral_status": "In progress",
        "current_care_stage": "Home and palliative support",
        "primary_contact": "Kavita Singh, spouse",
        "primary_phone": "905-555-0188",
        "primary_email": "kavita.singh@example.com",
        "community_zone": "Aurora",
        "service_need": "Palliative support",
        "connected_service": "Home care",
        "site": "Home care",
        "consent_status": "Consent confirmed",
        "care_plan_snapshot": "Coordination focus is home support reliability, caregiver communication, and appointment navigation.",
        "recent_interaction": "Coordinator confirmed weekday nursing schedule with spouse.",
        "missing_information": "Weekend coverage confirmation.",
    },
    {
        "patient_id": "P-1003",
        "patient_name": "Linda Moretti",
        "preferred_name": "Linda",
        "age": 72,
        "segment": "3AB",
        "risk_level": "Medium",
        "assigned_coordinator": "Unassigned",
        "current_status": "Assessment completed",
        "last_interaction": "2026-05-22",
        "next_action": "Assign care coordinator",
        "referral_status": "Pending coordinator",
        "current_care_stage": "Post-assessment navigation",
        "primary_contact": "Marco Moretti, son",
        "primary_phone": "905-555-0107",
        "primary_email": "marco.moretti@example.com",
        "community_zone": "King",
        "service_need": "Virtual hospital",
        "connected_service": "Virtual care",
        "site": "Virtual care",
        "consent_status": "Consent pending",
        "care_plan_snapshot": "Coordination focus is assignment, virtual care readiness, and next-step clarity.",
        "recent_interaction": "Assessment was completed and sent back to navigation intake.",
        "missing_information": "Named coordinator and confirmed virtual care eligibility.",
    },
    {
        "patient_id": "P-1004",
        "patient_name": "Daniel Walker",
        "preferred_name": "Daniel",
        "age": 68,
        "segment": "3A",
        "risk_level": "Low",
        "assigned_coordinator": "Sofia Ahmed",
        "current_status": "Virtual appointment booked",
        "last_interaction": "2026-05-26",
        "next_action": "Send appointment preparation instructions",
        "referral_status": "Booked",
        "current_care_stage": "Virtual specialist appointment",
        "primary_contact": "Claire Walker, sister",
        "primary_phone": "905-555-0142",
        "primary_email": "claire.walker@example.com",
        "community_zone": "East Gwillimbury",
        "service_need": "Virtual care",
        "connected_service": "Virtual care",
        "site": "Virtual care",
        "consent_status": "Consent confirmed",
        "care_plan_snapshot": "Coordination focus is appointment readiness and post-visit follow-up ownership.",
        "recent_interaction": "Virtual appointment date confirmed.",
        "missing_information": "Patient portal access confirmation.",
    },
    {
        "patient_id": "P-1005",
        "patient_name": "Nora Baptiste",
        "preferred_name": "Nora",
        "age": 81,
        "segment": "Palliative",
        "risk_level": "Medium",
        "assigned_coordinator": "Avery Thompson",
        "current_status": "Family meeting pending",
        "last_interaction": "2026-05-21",
        "next_action": "Schedule goals-of-care coordination meeting",
        "referral_status": "In progress",
        "current_care_stage": "Palliative navigation",
        "primary_contact": "Mia Baptiste, daughter",
        "primary_phone": "905-555-0161",
        "primary_email": "mia.baptiste@example.com",
        "community_zone": "Georgina",
        "service_need": "Palliative support",
        "connected_service": "Palliative support",
        "site": "Palliative support",
        "consent_status": "Consent confirmed",
        "care_plan_snapshot": "Coordination focus is family meeting logistics, caregiver support, and home service navigation.",
        "recent_interaction": "Family requested an evening meeting option.",
        "missing_information": "Preferred meeting time for family members.",
    },
    {
        "patient_id": "P-1006",
        "patient_name": "Peter Lawson",
        "preferred_name": "Peter",
        "age": 76,
        "segment": "3AC",
        "risk_level": "High",
        "assigned_coordinator": "Unassigned",
        "current_status": "Referral received",
        "last_interaction": "2026-05-20",
        "next_action": "Assign coordinator and verify referral package",
        "referral_status": "Submitted",
        "current_care_stage": "Intake and triage",
        "primary_contact": "Helen Brooks, friend",
        "primary_phone": "905-555-0175",
        "primary_email": "helen.brooks@example.com",
        "community_zone": "Newmarket",
        "service_need": "Heart failure clinic",
        "connected_service": "Heart failure clinic",
        "site": "Heart failure clinic",
        "consent_status": "Consent pending",
        "care_plan_snapshot": "Coordination focus is referral completeness and accountable owner assignment.",
        "recent_interaction": "Referral package arrived with missing contact preference.",
        "missing_information": "Coordinator assignment and preferred contact channel.",
    },
    {
        "patient_id": "P-1007",
        "patient_name": "Grace Ibrahim",
        "preferred_name": "Grace",
        "age": 89,
        "segment": "Palliative",
        "risk_level": "High",
        "assigned_coordinator": "Maya Chen",
        "current_status": "Transportation barrier identified",
        "last_interaction": "2026-05-25",
        "next_action": "Connect family to transportation support",
        "referral_status": "In progress",
        "current_care_stage": "Community support coordination",
        "primary_contact": "Omar Ibrahim, grandson",
        "primary_phone": "905-555-0125",
        "primary_email": "omar.ibrahim@example.com",
        "community_zone": "Aurora",
        "service_need": "Transportation support",
        "connected_service": "Transportation support",
        "site": "Community services",
        "consent_status": "Consent confirmed",
        "care_plan_snapshot": "Coordination focus is appointment access, transportation support, and caregiver communication.",
        "recent_interaction": "Family reported transportation barrier for upcoming appointment.",
        "missing_information": "Transportation provider availability.",
    },
    {
        "patient_id": "P-1008",
        "patient_name": "Thomas Nguyen",
        "preferred_name": "Thomas",
        "age": 74,
        "segment": "3A",
        "risk_level": "Medium",
        "assigned_coordinator": "Ethan Rivera",
        "current_status": "Follow-up pending",
        "last_interaction": "2026-05-18",
        "next_action": "Confirm post-clinic follow-up plan",
        "referral_status": "Completed referral",
        "current_care_stage": "Follow-up coordination",
        "primary_contact": "Anna Nguyen, wife",
        "primary_phone": "905-555-0190",
        "primary_email": "anna.nguyen@example.com",
        "community_zone": "Richmond Hill",
        "service_need": "Heart failure clinic",
        "connected_service": "Heart failure clinic",
        "site": "Heart failure clinic",
        "consent_status": "Consent confirmed",
        "care_plan_snapshot": "Coordination focus is post-clinic follow-up ownership and patient instructions.",
        "recent_interaction": "Clinic visit completed; follow-up ownership not yet confirmed.",
        "missing_information": "Owner for post-clinic follow-up call.",
    },
    {
        "patient_id": "P-1009",
        "patient_name": "Eleanor Hart",
        "preferred_name": "Eleanor",
        "age": 86,
        "segment": "Palliative",
        "risk_level": "Low",
        "assigned_coordinator": "Sofia Ahmed",
        "current_status": "Stable with supports",
        "last_interaction": "2026-05-27",
        "next_action": "Review monthly support plan",
        "referral_status": "Completed referral",
        "current_care_stage": "Ongoing navigation",
        "primary_contact": "Priya Hart, niece",
        "primary_phone": "905-555-0156",
        "primary_email": "priya.hart@example.com",
        "community_zone": "Whitchurch-Stouffville",
        "service_need": "Social support",
        "connected_service": "Home care",
        "site": "Home care",
        "consent_status": "Consent confirmed",
        "care_plan_snapshot": "Coordination focus is monthly support review and caregiver check-in.",
        "recent_interaction": "Supports confirmed active.",
        "missing_information": "None currently flagged.",
    },
    {
        "patient_id": "P-1010",
        "patient_name": "Martin Osei",
        "preferred_name": "Martin",
        "age": 70,
        "segment": "3AB",
        "risk_level": "High",
        "assigned_coordinator": "Jonah Patel",
        "current_status": "Eligibility review needed",
        "last_interaction": "2026-05-19",
        "next_action": "Confirm virtual hospital eligibility",
        "referral_status": "Needs more information",
        "current_care_stage": "Service eligibility review",
        "primary_contact": "Kofi Osei, brother",
        "primary_phone": "905-555-0113",
        "primary_email": "kofi.osei@example.com",
        "community_zone": "Bradford",
        "service_need": "Virtual hospital",
        "connected_service": "Virtual care",
        "site": "Virtual care",
        "consent_status": "Consent confirmed",
        "care_plan_snapshot": "Coordination focus is eligibility confirmation and family update.",
        "recent_interaction": "Virtual care team requested missing eligibility details.",
        "missing_information": "Eligibility criteria confirmation.",
    },
    {
        "patient_id": "P-1011",
        "patient_name": "Sarah McLeod",
        "preferred_name": "Sarah",
        "age": 79,
        "segment": "3A",
        "risk_level": "Medium",
        "assigned_coordinator": "Avery Thompson",
        "current_status": "Home care referral submitted",
        "last_interaction": "2026-05-23",
        "next_action": "Track home care intake outcome",
        "referral_status": "Submitted",
        "current_care_stage": "Home care referral tracking",
        "primary_contact": "Owen McLeod, son",
        "primary_phone": "905-555-0182",
        "primary_email": "owen.mcleod@example.com",
        "community_zone": "Newmarket",
        "service_need": "Home care",
        "connected_service": "Home care",
        "site": "Home care",
        "consent_status": "Consent confirmed",
        "care_plan_snapshot": "Coordination focus is home care intake tracking and clear next-step communication.",
        "recent_interaction": "Home care referral submitted.",
        "missing_information": "Intake outcome.",
    },
    {
        "patient_id": "P-1012",
        "patient_name": "Victor Almeida",
        "preferred_name": "Victor",
        "age": 83,
        "segment": "3AC",
        "risk_level": "Critical",
        "assigned_coordinator": "Maya Chen",
        "current_status": "Specialist response overdue",
        "last_interaction": "2026-05-17",
        "next_action": "Follow up delayed referral with intake desk",
        "referral_status": "Delayed",
        "current_care_stage": "Specialist referral tracking",
        "primary_contact": "Lucia Almeida, daughter",
        "primary_phone": "905-555-0198",
        "primary_email": "lucia.almeida@example.com",
        "community_zone": "Aurora",
        "service_need": "Heart failure clinic",
        "connected_service": "Heart failure clinic",
        "site": "Heart failure clinic",
        "consent_status": "Consent confirmed",
        "care_plan_snapshot": "Coordination focus is overdue specialist response, escalation, and family notification.",
        "recent_interaction": "Referral response overdue after central intake submission.",
        "missing_information": "Specialist response and escalation outcome.",
    },
]


EXTRA_PATIENTS = [
    {
        "patient_id": "P-1013",
        "coordination_id": "HF-1714",
        "patient_name": "Margaret Chen",
        "preferred_name": "Margaret",
        "age": 82,
        "segment": "3A",
        "risk_level": "High",
        "assigned_coordinator": "Maya Chen",
        "current_status": "Appointment scheduled",
        "last_interaction": "2026-06-03",
        "next_action": "Confirm patient has cardiology appointment details",
        "referral_status": "Booked",
        "current_care_stage": "Specialist appointment preparation",
        "primary_contact": "David Chen, son",
        "primary_phone": "905-555-0201",
        "primary_email": "david.chen@example.com",
        "community_zone": "Newmarket",
        "service_need": "Heart failure clinic",
        "connected_service": "Heart failure clinic",
        "site": "Heart failure clinic",
        "consent_status": "Consent confirmed",
        "care_plan_snapshot": "Coordination focus is appointment readiness, family update, and transportation confirmation.",
        "recent_interaction": "Cardiology appointment date received from intake.",
        "missing_information": "Transportation preference.",
    },
    {
        "patient_id": "P-1014",
        "coordination_id": "HF-1836",
        "patient_name": "Jose Ramirez",
        "preferred_name": "Jose",
        "age": 77,
        "segment": "3AB",
        "risk_level": "Medium",
        "assigned_coordinator": "Maya Chen",
        "current_status": "Appointment request pending",
        "last_interaction": "2026-06-02",
        "next_action": "Request expected booking window from intake",
        "referral_status": "In progress",
        "current_care_stage": "Referral tracking",
        "primary_contact": "Elena Ramirez, daughter",
        "primary_phone": "905-555-0202",
        "primary_email": "elena.ramirez@example.com",
        "community_zone": "Aurora",
        "service_need": "Heart failure clinic",
        "connected_service": "Heart failure clinic",
        "site": "Heart failure clinic",
        "consent_status": "Limited consent",
        "care_plan_snapshot": "Coordination focus is booking visibility and caregiver communication through approved contacts.",
        "recent_interaction": "Referral acknowledged by intake.",
        "missing_information": "Expected booking window.",
    },
    {
        "patient_id": "P-1015",
        "coordination_id": "PAL-2331",
        "patient_name": "Asha Verma",
        "preferred_name": "Asha",
        "age": 88,
        "segment": "Palliative",
        "risk_level": "High",
        "assigned_coordinator": "Maya Chen",
        "current_status": "Home care active",
        "last_interaction": "2026-06-01",
        "next_action": "Confirm home care visit schedule with family",
        "referral_status": "In progress",
        "current_care_stage": "Home and palliative supports",
        "primary_contact": "Ravi Verma, spouse",
        "primary_phone": "905-555-0203",
        "primary_email": "ravi.verma@example.com",
        "community_zone": "Richmond Hill",
        "service_need": "Home care",
        "connected_service": "Home care",
        "site": "Home care",
        "consent_status": "Consent confirmed",
        "care_plan_snapshot": "Coordination focus is home visit reliability, caregiver updates, and palliative support access.",
        "recent_interaction": "Home care team confirmed first visit completed.",
        "missing_information": "Weekend visit schedule.",
    },
    {
        "patient_id": "P-1016",
        "coordination_id": "HF-1902",
        "patient_name": "Brian Evans",
        "preferred_name": "Brian",
        "age": 69,
        "segment": "3AC",
        "risk_level": "Critical",
        "assigned_coordinator": "Maya Chen",
        "current_status": "Missing follow-up",
        "last_interaction": "2026-05-30",
        "next_action": "Assign follow-up owner and contact patient",
        "referral_status": "Needs more information",
        "current_care_stage": "Post-assessment follow-up",
        "primary_contact": "Carol Evans, wife",
        "primary_phone": "905-555-0204",
        "primary_email": "carol.evans@example.com",
        "community_zone": "East Gwillimbury",
        "service_need": "Virtual hospital",
        "connected_service": "Virtual care",
        "site": "Virtual care",
        "consent_status": "Consent confirmed",
        "care_plan_snapshot": "Coordination focus is closing follow-up gap and confirming virtual care eligibility.",
        "recent_interaction": "Assessment note received but no follow-up owner documented.",
        "missing_information": "Named follow-up owner.",
    },
    {
        "patient_id": "P-1017",
        "coordination_id": "TS-4108",
        "patient_name": "Helen Park",
        "preferred_name": "Helen",
        "age": 75,
        "segment": "3A",
        "risk_level": "Medium",
        "assigned_coordinator": "Maya Chen",
        "current_status": "Transportation support needed",
        "last_interaction": "2026-06-04",
        "next_action": "Confirm ride option for upcoming appointment",
        "referral_status": "In progress",
        "current_care_stage": "Appointment access support",
        "primary_contact": "Min Park, son",
        "primary_phone": "905-555-0205",
        "primary_email": "min.park@example.com",
        "community_zone": "Newmarket",
        "service_need": "Transportation support",
        "connected_service": "Transportation support",
        "site": "Community services",
        "consent_status": "Limited consent",
        "care_plan_snapshot": "Coordination focus is appointment access and minimum necessary sharing with transportation partner.",
        "recent_interaction": "Patient reported difficulty getting to clinic.",
        "missing_information": "Pickup requirement and ride confirmation.",
    },
    {
        "patient_id": "P-1018",
        "coordination_id": "PAL-2412",
        "patient_name": "Sophie Leblanc",
        "preferred_name": "Sophie",
        "age": 91,
        "segment": "Palliative",
        "risk_level": "Low",
        "assigned_coordinator": "Jonah Patel",
        "current_status": "Stable with supports",
        "last_interaction": "2026-06-02",
        "next_action": "Review monthly caregiver support plan",
        "referral_status": "Completed referral",
        "current_care_stage": "Ongoing support review",
        "primary_contact": "Marc Leblanc, nephew",
        "primary_phone": "905-555-0206",
        "primary_email": "marc.leblanc@example.com",
        "community_zone": "Georgina",
        "service_need": "Social support",
        "connected_service": "Palliative support",
        "site": "Palliative support",
        "consent_status": "Consent confirmed",
        "care_plan_snapshot": "Coordination focus is caregiver support, social needs, and monthly review.",
        "recent_interaction": "Caregiver support plan reviewed.",
        "missing_information": "None currently flagged.",
    },
    {
        "patient_id": "P-1019",
        "coordination_id": "HF-2017",
        "patient_name": "Owen Marshall",
        "preferred_name": "Owen",
        "age": 73,
        "segment": "3AB",
        "risk_level": "High",
        "assigned_coordinator": "Unassigned",
        "current_status": "Referral delayed",
        "last_interaction": "2026-05-29",
        "next_action": "Assign care manager and escalate delayed referral",
        "referral_status": "Delayed",
        "current_care_stage": "Intake delay",
        "primary_contact": "June Marshall, spouse",
        "primary_phone": "905-555-0207",
        "primary_email": "june.marshall@example.com",
        "community_zone": "Bradford",
        "service_need": "Heart failure clinic",
        "connected_service": "Heart failure clinic",
        "site": "Heart failure clinic",
        "consent_status": "Consent pending",
        "care_plan_snapshot": "Coordination focus is accountable owner assignment and delayed intake escalation.",
        "recent_interaction": "Referral has not received expected intake response.",
        "missing_information": "Care manager assignment and intake response window.",
    },
    {
        "patient_id": "P-1020",
        "coordination_id": "VH-3388",
        "patient_name": "Fatima Ali",
        "preferred_name": "Fatima",
        "age": 80,
        "segment": "3AC",
        "risk_level": "Medium",
        "assigned_coordinator": "Sofia Ahmed",
        "current_status": "Virtual appointment booked",
        "last_interaction": "2026-06-03",
        "next_action": "Send virtual visit instructions and confirm support person",
        "referral_status": "Booked",
        "current_care_stage": "Virtual visit preparation",
        "primary_contact": "Nadia Ali, daughter",
        "primary_phone": "905-555-0208",
        "primary_email": "nadia.ali@example.com",
        "community_zone": "Aurora",
        "service_need": "Virtual care",
        "connected_service": "Virtual care",
        "site": "Virtual care",
        "consent_status": "Consent confirmed",
        "care_plan_snapshot": "Coordination focus is virtual appointment readiness and patient notification.",
        "recent_interaction": "Virtual visit slot booked.",
        "missing_information": "Support person confirmation.",
    },
    {
        "patient_id": "P-1021",
        "coordination_id": "HC-4199",
        "patient_name": "Clara Wilson",
        "preferred_name": "Clara",
        "age": 85,
        "segment": "Palliative",
        "risk_level": "Medium",
        "assigned_coordinator": "Avery Thompson",
        "current_status": "Home care intake pending",
        "last_interaction": "2026-06-01",
        "next_action": "Track home care intake outcome and notify caregiver",
        "referral_status": "Submitted",
        "current_care_stage": "Home care referral tracking",
        "primary_contact": "Paula Wilson, daughter",
        "primary_phone": "905-555-0209",
        "primary_email": "paula.wilson@example.com",
        "community_zone": "King",
        "service_need": "Home care",
        "connected_service": "Home care",
        "site": "Home care",
        "consent_status": "Limited consent",
        "care_plan_snapshot": "Coordination focus is home care intake visibility and caregiver updates.",
        "recent_interaction": "Home care referral submitted.",
        "missing_information": "Intake date and first visit timing.",
    },
    {
        "patient_id": "P-1022",
        "coordination_id": "MH-5082",
        "patient_name": "George Martin",
        "preferred_name": "George",
        "age": 71,
        "segment": "3A",
        "risk_level": "Low",
        "assigned_coordinator": "Ethan Rivera",
        "current_status": "Caregiver support requested",
        "last_interaction": "2026-05-31",
        "next_action": "Route caregiver to mental health support intake",
        "referral_status": "In progress",
        "current_care_stage": "Community support navigation",
        "primary_contact": "Laura Martin, spouse",
        "primary_phone": "905-555-0210",
        "primary_email": "laura.martin@example.com",
        "community_zone": "Whitchurch-Stouffville",
        "service_need": "Mental health support",
        "connected_service": "Mental health support",
        "site": "Community services",
        "consent_status": "Consent confirmed",
        "care_plan_snapshot": "Coordination focus is caregiver support referral and service navigation.",
        "recent_interaction": "Caregiver requested coping support resources.",
        "missing_information": "Preferred counselling access pathway.",
    },
    {
        "patient_id": "P-1023",
        "coordination_id": "HF-2126",
        "patient_name": "Iris Cohen",
        "preferred_name": "Iris",
        "age": 79,
        "segment": "3AC",
        "risk_level": "Critical",
        "assigned_coordinator": "Maya Chen",
        "current_status": "Specialist response overdue",
        "last_interaction": "2026-06-01",
        "next_action": "Escalate specialist response and update caregiver",
        "referral_status": "Delayed",
        "current_care_stage": "Specialist referral tracking",
        "primary_contact": "Ruth Cohen, sister",
        "primary_phone": "905-555-0211",
        "primary_email": "ruth.cohen@example.com",
        "community_zone": "Newmarket",
        "service_need": "Heart failure clinic",
        "connected_service": "Heart failure clinic",
        "site": "Heart failure clinic",
        "consent_status": "Consent confirmed",
        "care_plan_snapshot": "Coordination focus is delayed referral escalation and caregiver communication.",
        "recent_interaction": "Caregiver asked whether the specialist team has responded.",
        "missing_information": "Specialist response and booking window.",
    },
    {
        "patient_id": "P-1024",
        "coordination_id": "PAL-2510",
        "patient_name": "Lillian Brooks",
        "preferred_name": "Lillian",
        "age": 87,
        "segment": "Palliative",
        "risk_level": "High",
        "assigned_coordinator": "Jonah Patel",
        "current_status": "Family meeting scheduled",
        "last_interaction": "2026-06-04",
        "next_action": "Send meeting details and confirm attendees",
        "referral_status": "Booked",
        "current_care_stage": "Palliative family meeting",
        "primary_contact": "Tara Brooks, daughter",
        "primary_phone": "905-555-0212",
        "primary_email": "tara.brooks@example.com",
        "community_zone": "Aurora",
        "service_need": "Palliative support",
        "connected_service": "Palliative support",
        "site": "Palliative support",
        "consent_status": "Consent confirmed",
        "care_plan_snapshot": "Coordination focus is family meeting logistics and palliative support access.",
        "recent_interaction": "Meeting time confirmed by palliative navigation.",
        "missing_information": "Final attendee list.",
    },
    {
        "patient_id": "P-1025",
        "coordination_id": "HF-2245",
        "patient_name": "Samuel Kim",
        "preferred_name": "Samuel",
        "age": 66,
        "segment": "3A",
        "risk_level": "Medium",
        "assigned_coordinator": "Unassigned",
        "current_status": "Assessment completed",
        "last_interaction": "2026-06-02",
        "next_action": "Assign care manager before next transition",
        "referral_status": "Pending coordinator",
        "current_care_stage": "Post-assessment navigation",
        "primary_contact": "Mina Kim, wife",
        "primary_phone": "905-555-0213",
        "primary_email": "mina.kim@example.com",
        "community_zone": "Richmond Hill",
        "service_need": "Heart failure clinic",
        "connected_service": "Heart failure clinic",
        "site": "Heart failure clinic",
        "consent_status": "Consent pending",
        "care_plan_snapshot": "Coordination focus is accountable care manager assignment and referral tracking.",
        "recent_interaction": "Assessment completed; no named care manager assigned.",
        "missing_information": "Care manager assignment.",
    },
    {
        "patient_id": "P-1026",
        "coordination_id": "TS-4260",
        "patient_name": "Patricia Young",
        "preferred_name": "Patricia",
        "age": 83,
        "segment": "3AB",
        "risk_level": "Medium",
        "assigned_coordinator": "Avery Thompson",
        "current_status": "Transportation option confirmed",
        "last_interaction": "2026-06-05",
        "next_action": "Confirm pickup time with patient",
        "referral_status": "In progress",
        "current_care_stage": "Transportation support",
        "primary_contact": "Ryan Young, son",
        "primary_phone": "905-555-0214",
        "primary_email": "ryan.young@example.com",
        "community_zone": "Bradford",
        "service_need": "Transportation support",
        "connected_service": "Transportation support",
        "site": "Community services",
        "consent_status": "Limited consent",
        "care_plan_snapshot": "Coordination focus is transportation logistics and appointment attendance support.",
        "recent_interaction": "Community partner confirmed a ride option.",
        "missing_information": "Final pickup time.",
    },
    {
        "patient_id": "P-1027",
        "coordination_id": "CC-6112",
        "patient_name": "Mei Wong",
        "preferred_name": "Mei",
        "age": 74,
        "segment": "3AC",
        "risk_level": "Low",
        "assigned_coordinator": "Sofia Ahmed",
        "current_status": "Community clinic follow-up scheduled",
        "last_interaction": "2026-06-03",
        "next_action": "Confirm clinic follow-up reminders",
        "referral_status": "Booked",
        "current_care_stage": "Community clinic follow-up",
        "primary_contact": "Alice Wong, niece",
        "primary_phone": "905-555-0215",
        "primary_email": "alice.wong@example.com",
        "community_zone": "East Gwillimbury",
        "service_need": "Community clinic",
        "connected_service": "Community Clinic",
        "site": "Community Clinic",
        "consent_status": "Consent confirmed",
        "care_plan_snapshot": "Coordination focus is community clinic follow-up and reminder visibility.",
        "recent_interaction": "Community clinic appointment scheduled.",
        "missing_information": "Reminder preference.",
    },
    {
        "patient_id": "P-1028",
        "coordination_id": "HF-2387",
        "patient_name": "Anthony Rossi",
        "preferred_name": "Anthony",
        "age": 78,
        "segment": "3A",
        "risk_level": "High",
        "assigned_coordinator": "Maya Chen",
        "current_status": "Appointment confirmation pending",
        "last_interaction": "2026-06-05",
        "next_action": "Confirm appointment time and notify family",
        "referral_status": "Submitted",
        "current_care_stage": "Appointment scheduling",
        "primary_contact": "Giulia Rossi, daughter",
        "primary_phone": "905-555-0216",
        "primary_email": "giulia.rossi@example.com",
        "community_zone": "Newmarket",
        "service_need": "Heart failure clinic",
        "connected_service": "Heart failure clinic",
        "site": "Heart failure clinic",
        "consent_status": "Consent confirmed",
        "care_plan_snapshot": "Coordination focus is appointment visibility and family notification.",
        "recent_interaction": "Clinic requested scheduling confirmation.",
        "missing_information": "Confirmed appointment time.",
    },
    {
        "patient_id": "P-1029",
        "coordination_id": "PAL-2678",
        "patient_name": "Doris Miller",
        "preferred_name": "Doris",
        "age": 90,
        "segment": "Palliative",
        "risk_level": "Medium",
        "assigned_coordinator": "Unassigned",
        "current_status": "Palliative support request submitted",
        "last_interaction": "2026-06-04",
        "next_action": "Assign care manager and confirm support request",
        "referral_status": "Pending coordinator",
        "current_care_stage": "Palliative intake",
        "primary_contact": "Beth Miller, daughter",
        "primary_phone": "905-555-0217",
        "primary_email": "beth.miller@example.com",
        "community_zone": "Georgina",
        "service_need": "Palliative support",
        "connected_service": "Palliative support",
        "site": "Palliative support",
        "consent_status": "Consent pending",
        "care_plan_snapshot": "Coordination focus is care manager assignment and palliative intake visibility.",
        "recent_interaction": "Support request submitted by primary care.",
        "missing_information": "Care manager assignment and family contact preference.",
    },
    {
        "patient_id": "P-1030",
        "coordination_id": "HC-4375",
        "patient_name": "Neil Thompson",
        "preferred_name": "Neil",
        "age": 72,
        "segment": "3AB",
        "risk_level": "Low",
        "assigned_coordinator": "Ethan Rivera",
        "current_status": "Home care active",
        "last_interaction": "2026-06-06",
        "next_action": "Review home care activation after first week",
        "referral_status": "Completed referral",
        "current_care_stage": "Home care monitoring",
        "primary_contact": "Erin Thompson, daughter",
        "primary_phone": "905-555-0218",
        "primary_email": "erin.thompson@example.com",
        "community_zone": "Aurora",
        "service_need": "Home care",
        "connected_service": "Home care",
        "site": "Home care",
        "consent_status": "Consent confirmed",
        "care_plan_snapshot": "Coordination focus is home care activation monitoring and patient instructions.",
        "recent_interaction": "First home care visit completed.",
        "missing_information": "First-week follow-up outcome.",
    },
]


CARE_TEAM = [
    {"patient_id": "P-1001", "name": "Maya Chen", "role": "Care Coordinator", "organization": "Southlake navigation", "contact": "maya.chen@connectedcare.ca"},
    {"patient_id": "P-1001", "name": "Dr. Priya Nair", "role": "Cardiology Specialist", "organization": "Heart failure clinic", "contact": "specialist.demo@connectedcare.ca"},
    {"patient_id": "P-1001", "name": "Elise Grant", "role": "Primary caregiver", "organization": "Family", "contact": "elise.grant@example.com"},
    {"patient_id": "P-1002", "name": "Jonah Patel", "role": "Care Coordinator", "organization": "Southlake navigation", "contact": "jonah.patel@connectedcare.ca"},
    {"patient_id": "P-1002", "name": "Jordan Brooks", "role": "Community Provider", "organization": "Home care", "contact": "community.demo@connectedcare.ca"},
    {"patient_id": "P-1007", "name": "Maya Chen", "role": "Care Coordinator", "organization": "Southlake navigation", "contact": "maya.chen@connectedcare.ca"},
    {"patient_id": "P-1007", "name": "Omar Ibrahim", "role": "Primary caregiver", "organization": "Family", "contact": "omar.ibrahim@example.com"},
    {"patient_id": "P-1012", "name": "Maya Chen", "role": "Care Coordinator", "organization": "Southlake navigation", "contact": "maya.chen@connectedcare.ca"},
    {"patient_id": "P-1012", "name": "Dr. Priya Nair", "role": "Cardiology Specialist", "organization": "Heart failure clinic", "contact": "specialist.demo@connectedcare.ca"},
]


APPOINTMENTS = [
    {"patient_id": "P-1001", "appointment_date": "2026-06-03", "appointment_time": "10:30 AM", "appointment_type": "Cardiology intake review", "location": "Heart failure clinic", "status": "Requested", "follow_up_owner": "Maya Chen", "next_step_after_appointment": "Confirm booking window and notify family", "patient_notified": "No"},
    {"patient_id": "P-1002", "appointment_date": "2026-05-31", "appointment_time": "2:00 PM", "appointment_type": "Home nursing check-in", "location": "Home care", "status": "Confirmed", "follow_up_owner": "Jonah Patel", "next_step_after_appointment": "Confirm weekend coverage plan", "patient_notified": "Yes"},
    {"patient_id": "P-1004", "appointment_date": "2026-06-02", "appointment_time": "9:15 AM", "appointment_type": "Virtual cardiology appointment", "location": "Virtual care", "status": "Booked", "follow_up_owner": "Sofia Ahmed", "next_step_after_appointment": "Send virtual visit instructions", "patient_notified": "Yes"},
    {"patient_id": "P-1007", "appointment_date": "2026-06-05", "appointment_time": "1:30 PM", "appointment_type": "Community support navigation", "location": "Phone", "status": "Pending transportation", "follow_up_owner": "Maya Chen", "next_step_after_appointment": "Confirm transportation option before call", "patient_notified": "In progress"},
    {"patient_id": "P-1012", "appointment_date": "2026-06-04", "appointment_time": "11:45 AM", "appointment_type": "Specialist intake callback", "location": "Heart failure clinic", "status": "Awaiting confirmation", "follow_up_owner": "Maya Chen", "next_step_after_appointment": "Escalate if response window is missed", "patient_notified": "No"},
]


REFERRALS = [
    {"referral_id": "R-3001", "patient_id": "P-1001", "service": "Heart failure clinic", "submitted_date": "2026-05-12", "status": "Delayed", "owner": "Central cardiology intake", "next_step": "Escalate and request expected booking window"},
    {"referral_id": "R-3002", "patient_id": "P-1002", "service": "Palliative support", "submitted_date": "2026-05-09", "status": "In progress", "owner": "Palliative navigation", "next_step": "Confirm weekend home care coverage"},
    {"referral_id": "R-3003", "patient_id": "P-1003", "service": "Virtual hospital", "submitted_date": "2026-05-10", "status": "Pending coordinator", "owner": "Intake team", "next_step": "Assign coordinator"},
    {"referral_id": "R-3004", "patient_id": "P-1006", "service": "Heart failure clinic", "submitted_date": "2026-05-20", "status": "Submitted", "owner": "Intake team", "next_step": "Verify referral package"},
    {"referral_id": "R-3005", "patient_id": "P-1011", "service": "Home care", "submitted_date": "2026-05-23", "status": "Submitted", "owner": "Home care intake", "next_step": "Track intake outcome"},
    {"referral_id": "R-3006", "patient_id": "P-1012", "service": "Heart failure clinic", "submitted_date": "2026-05-06", "status": "Delayed", "owner": "Central cardiology intake", "next_step": "Escalate overdue response"},
]


TASKS = [
    {"task_id": "T-2001", "priority": "Critical", "patient_id": "P-1001", "patient": "Amelia Grant", "owner": "Maya Chen", "due_date": "2026-05-28", "status": "Open", "task_type": "Delayed referral", "next_step": "Call intake queue and update family", "description": "Follow up delayed cardiology referral and document response"},
    {"task_id": "T-2002", "priority": "High", "patient_id": "P-1003", "patient": "Linda Moretti", "owner": "Intake team", "due_date": "2026-05-29", "status": "Open", "task_type": "Coordinator assignment", "next_step": "Assign named coordinator", "description": "Assign a care coordinator following completed assessment"},
    {"task_id": "T-2003", "priority": "High", "patient_id": "P-1006", "patient": "Peter Lawson", "owner": "Intake team", "due_date": "2026-05-28", "status": "Open", "task_type": "Coordinator assignment", "next_step": "Verify package and assign coordinator", "description": "Assign coordinator and verify referral package completeness"},
    {"task_id": "T-2004", "priority": "Medium", "patient_id": "P-1002", "patient": "Robert Singh", "owner": "Jonah Patel", "due_date": "2026-05-30", "status": "In progress", "task_type": "Home care", "next_step": "Confirm weekend coverage", "description": "Confirm home care eligibility and weekend nursing coverage"},
    {"task_id": "T-2005", "priority": "Medium", "patient_id": "P-1004", "patient": "Daniel Walker", "owner": "Sofia Ahmed", "due_date": "2026-05-31", "status": "Open", "task_type": "Virtual care", "next_step": "Send virtual appointment instructions", "description": "Send virtual appointment preparation and access instructions"},
    {"task_id": "T-2006", "priority": "Critical", "patient_id": "P-1012", "patient": "Victor Almeida", "owner": "Maya Chen", "due_date": "2026-05-28", "status": "Open", "task_type": "Delayed referral", "next_step": "Escalate overdue specialist response", "description": "Escalate overdue specialist response through intake pathway"},
    {"task_id": "T-2007", "priority": "Medium", "patient_id": "P-1007", "patient": "Grace Ibrahim", "owner": "Maya Chen", "due_date": "2026-06-01", "status": "In progress", "task_type": "Social support", "next_step": "Confirm transportation options", "description": "Connect family to transportation and caregiver support options"},
    {"task_id": "T-2008", "priority": "Low", "patient_id": "P-1009", "patient": "Eleanor Hart", "owner": "Sofia Ahmed", "due_date": "2026-06-05", "status": "Completed", "task_type": "Palliative support", "next_step": "Review again next month", "description": "Review monthly support plan and confirm primary contact"},
    {"task_id": "T-2009", "priority": "High", "patient_id": "P-1010", "patient": "Martin Osei", "owner": "Jonah Patel", "due_date": "2026-05-29", "status": "Open", "task_type": "Eligibility", "next_step": "Confirm virtual hospital eligibility", "description": "Confirm virtual hospital eligibility requirements"},
    {"task_id": "T-2010", "priority": "Medium", "patient_id": "P-1011", "patient": "Sarah McLeod", "owner": "Avery Thompson", "due_date": "2026-06-02", "status": "In progress", "task_type": "Home care", "next_step": "Track intake outcome", "description": "Track home care intake outcome and update next action"},
]


SERVICES = [
    {"service": "Heart failure clinic", "service_type": "Specialty clinic", "eligibility": "Advanced care patients with referral and intake package", "referral_requirement": "PCP or specialist referral required", "contact_pathway": "Central cardiology intake queue", "availability_status": "Limited capacity", "average_wait": "10-15 business days", "best_fit_segment": "3A, 3AC"},
    {"service": "Virtual hospital", "service_type": "Virtual care", "eligibility": "Patients suitable for remote monitoring and escalation support", "referral_requirement": "Eligibility review required", "contact_pathway": "Virtual care operations desk", "availability_status": "Available", "average_wait": "2-4 business days", "best_fit_segment": "3AB, 3AC"},
    {"service": "Home care", "service_type": "Community care", "eligibility": "Patients requiring in-home nursing, personal support, or therapy", "referral_requirement": "Referral package and consent required", "contact_pathway": "Ontario Health atHome coordination pathway", "availability_status": "Available", "average_wait": "3-7 business days", "best_fit_segment": "3A, Palliative"},
    {"service": "Palliative support", "service_type": "Palliative care", "eligibility": "Patients requiring symptom support, planning, or caregiver support", "referral_requirement": "Clinician referral or coordinator request", "contact_pathway": "Palliative navigation line", "availability_status": "Available", "average_wait": "1-3 business days", "best_fit_segment": "Palliative"},
    {"service": "Mental health support", "service_type": "Community support", "eligibility": "Patients or caregivers needing counselling or coping support", "referral_requirement": "Self-referral or coordinator referral accepted", "contact_pathway": "Regional mental health access line", "availability_status": "Limited capacity", "average_wait": "2-3 weeks", "best_fit_segment": "3A, Palliative"},
    {"service": "Social support", "service_type": "Community support", "eligibility": "Patients with financial, food, housing, caregiver, or isolation needs", "referral_requirement": "Coordinator referral recommended", "contact_pathway": "Community services directory", "availability_status": "Available", "average_wait": "Same week", "best_fit_segment": "3AB, Palliative"},
    {"service": "Transportation support", "service_type": "Community support", "eligibility": "Patients with travel barriers to appointments or treatments", "referral_requirement": "Coordinator request and eligibility confirmation", "contact_pathway": "Community transportation partners", "availability_status": "Waitlist", "average_wait": "Variable by route", "best_fit_segment": "3A, Palliative"},
    {"service": "Community Clinic", "service_type": "Community clinic", "eligibility": "Patients needing local follow-up, education, or community-based check-ins", "referral_requirement": "Care manager routing or clinic referral pathway", "contact_pathway": "Community clinic coordination desk", "availability_status": "Available", "average_wait": "3-5 business days", "best_fit_segment": "3A, 3AB"},
]


TIMELINE = [
    {"patient_id": "P-1001", "event_date": "2026-05-12", "event_type": "Referral", "event_title": "PCP referral submitted", "event_detail": "Referral package submitted for heart failure assessment.", "source_system": "Referral system"},
    {"patient_id": "P-1001", "event_date": "2026-05-16", "event_type": "Assessment", "event_title": "Heart failure assessment completed", "event_detail": "Assessment completion signal received from source EMR.", "source_system": "Epic"},
    {"patient_id": "P-1001", "event_date": "2026-05-18", "event_type": "Coordination", "event_title": "Care coordinator assigned", "event_detail": "Maya Chen assigned as navigation owner.", "source_system": "Connected Care Hub"},
    {"patient_id": "P-1001", "event_date": "2026-05-24", "event_type": "Delay", "event_title": "Specialist response overdue", "event_detail": "Referral queue has exceeded expected response window.", "source_system": "Referral system"},
    {"patient_id": "P-1002", "event_date": "2026-05-09", "event_type": "Referral", "event_title": "Palliative support referral submitted", "event_detail": "Community palliative support requested.", "source_system": "Referral system"},
    {"patient_id": "P-1002", "event_date": "2026-05-20", "event_type": "Service", "event_title": "Home care activated", "event_detail": "Home nursing and personal support coordination started.", "source_system": "Home care"},
    {"patient_id": "P-1002", "event_date": "2026-05-27", "event_type": "Follow-up", "event_title": "Follow-up pending", "event_detail": "Weekend nursing coverage needs confirmation.", "source_system": "Connected Care Hub"},
    {"patient_id": "P-1003", "event_date": "2026-05-10", "event_type": "Referral", "event_title": "PCP referral submitted", "event_detail": "Advanced care referral submitted for review.", "source_system": "Referral system"},
    {"patient_id": "P-1003", "event_date": "2026-05-22", "event_type": "Gap", "event_title": "Care coordinator unassigned", "event_detail": "No accountable coordinator assigned after assessment.", "source_system": "Connected Care Hub"},
    {"patient_id": "P-1004", "event_date": "2026-05-26", "event_type": "Appointment", "event_title": "Virtual cardiology appointment booked", "event_detail": "Virtual appointment scheduled with preparation instructions pending.", "source_system": "Virtual care"},
    {"patient_id": "P-1005", "event_date": "2026-05-21", "event_type": "Follow-up", "event_title": "Family meeting pending", "event_detail": "Family availability and support plan need confirmation.", "source_system": "Connected Care Hub"},
    {"patient_id": "P-1006", "event_date": "2026-05-20", "event_type": "Gap", "event_title": "Coordinator unassigned at intake", "event_detail": "Referral received with no named coordinator.", "source_system": "Connected Care Hub"},
    {"patient_id": "P-1007", "event_date": "2026-05-25", "event_type": "Barrier", "event_title": "Transportation barrier identified", "event_detail": "Family reports transportation barrier for appointment access.", "source_system": "Patient portal"},
    {"patient_id": "P-1008", "event_date": "2026-05-16", "event_type": "Appointment", "event_title": "Clinic visit completed", "event_detail": "Heart failure clinic visit completed; follow-up owner pending.", "source_system": "Community clinic"},
    {"patient_id": "P-1009", "event_date": "2026-05-27", "event_type": "Service", "event_title": "Home and community supports active", "event_detail": "Monthly review remains scheduled.", "source_system": "Home care"},
    {"patient_id": "P-1010", "event_date": "2026-05-19", "event_type": "Gap", "event_title": "Eligibility review needed", "event_detail": "Eligibility criteria not yet confirmed.", "source_system": "Virtual care"},
    {"patient_id": "P-1011", "event_date": "2026-05-23", "event_type": "Service", "event_title": "Home care referral submitted", "event_detail": "Home care intake outcome pending.", "source_system": "Home care"},
    {"patient_id": "P-1012", "event_date": "2026-05-06", "event_type": "Referral", "event_title": "PCP referral submitted", "event_detail": "Specialist referral submitted through central intake.", "source_system": "Referral system"},
    {"patient_id": "P-1012", "event_date": "2026-05-17", "event_type": "Delay", "event_title": "Specialist response overdue", "event_detail": "Specialist response is overdue and requires escalation.", "source_system": "Referral system"},
]


AUDIT_LOGS = [
    {"timestamp": "2026-05-28 09:30", "user": "Maya Chen", "role": "Care Coordinator", "action": "Viewed referral status", "patient": "Amelia Grant", "data_category": "Referral status"},
    {"timestamp": "2026-05-28 09:44", "user": "Maya Chen", "role": "Care Coordinator", "action": "Updated next coordination action", "patient": "Victor Almeida", "data_category": "Coordination task"},
    {"timestamp": "2026-05-28 10:05", "user": "Dr. Priya Nair", "role": "Clinician / Specialist", "action": "Viewed journey timeline", "patient": "Amelia Grant", "data_category": "Care journey summary"},
    {"timestamp": "2026-05-28 10:22", "user": "Jordan Brooks", "role": "Community Provider", "action": "Viewed home care referral update", "patient": "Robert Singh", "data_category": "Service status"},
    {"timestamp": "2026-05-28 10:45", "user": "System Admin", "role": "System Admin", "action": "Viewed population segmentation", "patient": "N/A", "data_category": "Aggregated metrics"},
    {"timestamp": "2026-05-28 11:10", "user": "Elise Grant", "role": "Patient / Caregiver", "action": "Viewed my care journey", "patient": "Amelia Grant", "data_category": "Patient portal summary"},
]

COORDINATION_IDS = {
    "P-1001": "HF-1023",
    "P-1002": "PAL-2041",
    "P-1003": "VH-3104",
    "P-1004": "HF-1187",
    "P-1005": "PAL-2098",
    "P-1006": "HF-1432",
    "P-1007": "PAL-2186",
    "P-1008": "HF-1275",
    "P-1009": "PAL-2254",
    "P-1010": "VH-3270",
    "P-1011": "HC-4026",
    "P-1012": "HF-1568",
}

CONSENT_FLAGS = {
    "P-1001": "Consent confirmed",
    "P-1002": "Consent confirmed",
    "P-1003": "Consent pending",
    "P-1004": "Limited consent",
    "P-1005": "Consent confirmed",
    "P-1006": "Consent pending",
    "P-1007": "Limited consent",
    "P-1008": "Consent confirmed",
    "P-1009": "Consent confirmed",
    "P-1010": "Limited consent",
    "P-1011": "Consent confirmed",
    "P-1012": "Consent confirmed",
}


def assigned_organizations(row: pd.Series) -> str:
    organizations = {"Southlake Navigation", str(row["site"]), str(row["connected_service"])}
    if "Heart failure" in str(row["service_need"]):
        organizations.add("Heart failure clinic")
    if "Virtual" in str(row["service_need"]):
        organizations.add("Virtual care")
    if "Home care" in str(row["service_need"]) or str(row["connected_service"]) == "Home care":
        organizations.add("Home care")
    if "Transportation" in str(row["service_need"]):
        organizations.add("Transportation support")
    return "; ".join(sorted(org for org in organizations if org and org != "nan"))


def normalize_audit_logs(patients: pd.DataFrame, logs: pd.DataFrame) -> pd.DataFrame:
    by_name = patients.set_index("full_name")["coordination_id"].to_dict()
    normalized = logs.copy()
    normalized["user"] = normalized.apply(
        lambda row: "Patient portal user" if row["role"] == "Patient / Caregiver" else row["user"],
        axis=1,
    )
    normalized["organization"] = normalized["role"].map(
        {
            "Care Coordinator": "Southlake Navigation",
            "Clinician / Specialist": "Heart failure clinic",
            "Community Provider": "Home care",
            "System Admin": "Southlake IDIS",
            "Patient / Caregiver": "Patient portal",
        }
    )
    normalized["coordination_id"] = normalized["patient"].map(by_name).fillna("Aggregated")
    normalized["data_category_accessed"] = normalized["data_category"]
    normalized["purpose"] = normalized["role"].map(
        {
            "Care Coordinator": "Referral follow-up",
            "Clinician / Specialist": "Specialist referral review",
            "Community Provider": "Service coordination",
            "System Admin": "System governance",
            "Patient / Caregiver": "Personal care journey review",
        }
    )
    return normalized[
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
    ]


def recommended_coordination_step(row: pd.Series) -> str:
    status = f"{row.get('referral_status', '')} {row.get('current_status', '')}".lower()
    if "delayed" in status or "overdue" in status:
        return "Contact intake queue and update patient/family on expected response window."
    if "booked" in status or "scheduled" in status or "appointment" in status:
        return "Confirm patient has appointment details and transportation support if needed."
    if "missing follow-up" in status or "follow-up" in status:
        return "Assign follow-up owner and document expected next contact."
    if str(row.get("assigned_coordinator", "")) == "Unassigned":
        return "Assign accountable care manager before next transition."
    if "home care" in status:
        return "Confirm activation status with home care partner and update caregiver."
    return str(row.get("next_action", "Document next coordination step and owner."))


def default_referral_status(row: pd.Series) -> str:
    if "booked" in str(row.get("referral_status", "")).lower():
        return "Booked"
    if "completed" in str(row.get("referral_status", "")).lower():
        return "Completed referral"
    return str(row.get("referral_status", "Submitted"))


def generate_support_records(patients: pd.DataFrame) -> dict[str, pd.DataFrame]:
    care_team_rows = []
    appointment_rows = []
    referral_rows = []
    task_rows = []
    timeline_rows = []
    for index, row in patients.reset_index(drop=True).iterrows():
        patient_id = row["patient_id"]
        coordinator = row["assigned_coordinator"]
        if coordinator != "Unassigned":
            care_team_rows.append(
                {
                    "patient_id": patient_id,
                    "name": coordinator,
                    "role": "Care Coordinator",
                    "organization": "Southlake navigation",
                    "contact": f"{coordinator.lower().replace(' ', '.')}@connectedcare.ca",
                }
            )
        care_team_rows.extend(
            [
                {
                    "patient_id": patient_id,
                    "name": row["primary_contact"].split(",")[0],
                    "role": "Primary caregiver",
                    "organization": "Family",
                    "contact": row["primary_email"],
                },
                {
                    "patient_id": patient_id,
                    "name": row["connected_service"],
                    "role": "Service partner",
                    "organization": row["connected_service"],
                    "contact": "partner.directory@connectedcare.ca",
                },
            ]
        )
        referral_rows.append(
            {
                "referral_id": f"R-{3300 + index}",
                "patient_id": patient_id,
                "service": row["service_need"],
                "submitted_date": row["last_interaction"],
                "status": default_referral_status(row),
                "owner": row["connected_service"] if coordinator != "Unassigned" else "Navigation intake",
                "next_step": recommended_coordination_step(row),
            }
        )
        appt_status = "Requested"
        appt_time = "Time pending"
        if row["referral_status"] in ["Booked", "Completed referral"]:
            appt_status = "Booked"
            appt_time = "10:00 AM"
        elif "pending" in str(row["current_status"]).lower() or row["referral_status"] in ["Submitted", "In progress"]:
            appt_status = "Awaiting confirmation"
        appointment_rows.append(
            {
                "patient_id": patient_id,
                "appointment_date": (pd.to_datetime(row["last_interaction"]) + pd.Timedelta(days=7)).strftime("%Y-%m-%d"),
                "appointment_time": appt_time,
                "appointment_type": f"{row['service_need']} coordination appointment",
                "location": row["connected_service"],
                "status": appt_status,
                "follow_up_owner": coordinator if coordinator != "Unassigned" else "Navigation intake",
                "next_step_after_appointment": recommended_coordination_step(row),
                "patient_notified": "Yes" if appt_status == "Booked" else "No",
            }
        )
        if row["referral_status"] not in ["Completed referral"]:
            task_rows.append(
                {
                    "task_id": f"T-{2400 + index}",
                    "priority": "Critical" if row["risk_level"] == "Critical" else ("High" if row["risk_level"] == "High" else "Medium"),
                    "patient_id": patient_id,
                    "patient": row["patient_name"],
                    "owner": coordinator if coordinator != "Unassigned" else "Intake team",
                    "due_date": (pd.to_datetime(row["last_interaction"]) + pd.Timedelta(days=2)).strftime("%Y-%m-%d"),
                    "status": "In progress" if coordinator != "Unassigned" and row["referral_status"] == "In progress" else "Open",
                    "task_type": "Care manager follow-up" if coordinator != "Unassigned" else "Care manager assignment",
                    "next_step": recommended_coordination_step(row),
                    "description": f"Coordinate next step for {row['service_need']}.",
                }
            )
        timeline_rows.extend(
            [
                {
                    "patient_id": patient_id,
                    "event_date": row["last_interaction"],
                    "event_type": "Referral",
                    "event_title": f"{row['service_need']} referral status updated",
                    "event_detail": row["recent_interaction"],
                    "source_system": "Referral system",
                },
                {
                    "patient_id": patient_id,
                    "event_date": (pd.to_datetime(row["last_interaction"]) + pd.Timedelta(days=1)).strftime("%Y-%m-%d"),
                    "event_type": "Coordination" if coordinator != "Unassigned" else "Gap",
                    "event_title": "Care manager assigned" if coordinator != "Unassigned" else "Care manager assignment needed",
                    "event_detail": row["next_action"],
                    "source_system": "Connected Care Hub",
                },
            ]
        )
    return {
        "care_team": pd.DataFrame(care_team_rows),
        "appointments": pd.DataFrame(appointment_rows),
        "referrals": pd.DataFrame(referral_rows),
        "tasks": pd.DataFrame(task_rows),
        "timeline": pd.DataFrame(timeline_rows),
    }


def load_data() -> dict[str, pd.DataFrame]:
    all_patients = PATIENTS + EXTRA_PATIENTS
    frames = {
        "users": pd.DataFrame(USERS),
        "patients": pd.DataFrame(all_patients),
        "care_team": pd.DataFrame(CARE_TEAM),
        "appointments": pd.DataFrame(APPOINTMENTS),
        "referrals": pd.DataFrame(REFERRALS),
        "tasks": pd.DataFrame(TASKS),
        "services": pd.DataFrame(SERVICES),
        "timeline": pd.DataFrame(TIMELINE),
        "audit_logs": pd.DataFrame(AUDIT_LOGS),
    }
    generated = generate_support_records(frames["patients"])
    for key in ["care_team", "appointments", "referrals", "tasks", "timeline"]:
        existing_ids = set(frames[key]["patient_id"].unique()) if not frames[key].empty else set()
        add_rows = generated[key][~generated[key]["patient_id"].isin(existing_ids)]
        frames[key] = pd.concat([frames[key], add_rows], ignore_index=True)

    for key, date_cols in {
        "patients": ["last_interaction"],
        "appointments": ["appointment_date"],
        "referrals": ["submitted_date"],
        "tasks": ["due_date"],
        "timeline": ["event_date"],
        "audit_logs": ["timestamp"],
    }.items():
        for col in date_cols:
            frames[key][col] = pd.to_datetime(frames[key][col])

    patients = frames["patients"]
    patients["internal_patient_id"] = patients["patient_id"]
    mapped_ids = patients["patient_id"].map(COORDINATION_IDS)
    if "coordination_id" in patients.columns:
        patients["coordination_id"] = mapped_ids.fillna(patients["coordination_id"])
    else:
        patients["coordination_id"] = mapped_ids.fillna(patients["patient_id"])
    patients["full_name"] = patients["patient_name"]
    patients["risk"] = patients["risk_level"]
    patients["coordinator"] = patients["assigned_coordinator"]
    patients["consent_flags"] = patients["patient_id"].map(CONSENT_FLAGS).fillna(patients["consent_status"])
    patients["consent_status"] = patients["consent_flags"]
    patients["assigned_organizations"] = patients.apply(assigned_organizations, axis=1)
    appointment_status = frames["appointments"].sort_values("appointment_date").groupby("patient_id")["status"].last()
    patients["appointment_status"] = patients["patient_id"].map(appointment_status).fillna("No appointment listed")
    patients["care_manager"] = patients["assigned_coordinator"]
    patients["current_stage"] = patients["current_care_stage"]
    patients["recommended_next_step"] = patients.apply(recommended_coordination_step, axis=1)
    patients["partner_updates"] = patients.apply(
        lambda row: f"{row['connected_service']}: {recommended_coordination_step(row)}",
        axis=1,
    )
    frames["patients"] = patients

    for key in ["care_team", "appointments", "referrals", "tasks", "timeline"]:
        frames[key] = frames[key].merge(
            patients[["patient_id", "coordination_id"]],
            on="patient_id",
            how="left",
        )
    timeline = frames["timeline"]
    if "owner" not in timeline.columns:
        timeline["owner"] = timeline["event_type"].map(
            {
                "Referral": "Central intake",
                "Assessment": "Source clinical team",
                "Coordination": "Care Manager / Navigator",
                "Appointment": "Assigned care manager",
                "Follow-up": "Assigned care manager",
                "Service": "Service partner",
                "Gap": "Navigation intake",
                "Delay": "Referral intake",
                "Barrier": "Care Manager / Navigator",
            }
        ).fillna("Connected Care Hub")
    if "next_step" not in timeline.columns:
        timeline["next_step"] = timeline["event_type"].map(
            {
                "Referral": "Review referral package",
                "Assessment": "Confirm coordination summary is visible",
                "Coordination": "Track next transition and update patient/family",
                "Appointment": "Notify patient and confirm transportation if needed",
                "Follow-up": "Assign owner for next contact",
                "Service": "Confirm activation status with partner",
                "Gap": "Assign accountable care manager",
                "Delay": "Escalate intake queue and document response window",
                "Barrier": "Confirm support option and update care team",
            }
        ).fillna("Document next coordination action")
    frames["timeline"] = timeline
    frames["audit_logs"] = normalize_audit_logs(patients, frames["audit_logs"])
    return frames
