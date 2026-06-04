def inject_css() -> None:
    import streamlit as st

    st.html(
        """
        <style>
        :root {
            --southlake-blue: #005c83;
            --southlake-blue-dark: #073f5a;
            --teal: #15847d;
            --mint: #e8f5f2;
            --sky: #eaf5fb;
            --bg: #f5f8fa;
            --card: #ffffff;
            --line: #d7e4ea;
            --ink: #172b35;
            --muted: #657987;
            --green: #26735f;
            --amber: #956313;
            --red: #a13838;
            --shadow: 0 14px 34px rgba(7, 63, 90, 0.08);
        }

        .stApp {
            background: var(--bg);
            color: var(--ink);
        }

        [data-testid="stSidebar"] {
            background: #ffffff;
            border-right: 1px solid var(--line);
        }

        .block-container {
            max-width: 1500px;
            padding-top: 2.15rem;
            padding-bottom: 3rem;
        }

        h1, h2, h3 {
            letter-spacing: 0;
            color: var(--ink);
        }

        .landing-wrap {
            max-width: 1280px;
            margin: 0.8rem auto 0;
        }

        .login-hero-image {
            position: relative;
            border: 1px solid var(--line);
            border-radius: 16px;
            box-shadow: var(--shadow);
            overflow: hidden;
            background: var(--southlake-blue-dark);
            margin-bottom: 1.65rem;
        }

        .login-hero-image img {
            display: block;
            width: 100%;
            height: auto;
            object-fit: contain;
        }

        .login-hero-overlay {
            display: none;
            position: absolute;
            inset: 0;
            display: flex;
            flex-direction: column;
            justify-content: flex-end;
            padding: 2.1rem;
            background: linear-gradient(0deg, rgba(7, 63, 90, 0.72), rgba(7, 63, 90, 0.08) 62%);
        }

        .login-hero-overlay h1 {
            color: #ffffff;
            font-size: clamp(2.1rem, 4vw, 3.45rem);
            line-height: 1.04;
            margin: 0 0 0.45rem;
            max-width: 760px;
        }

        .login-hero-overlay p {
            color: rgba(255, 255, 255, 0.9);
            font-size: 1.04rem;
            margin: 0;
            max-width: 740px;
        }

        .login-hero-overlay .eyebrow {
            color: #d8f3ef;
        }

        .eyebrow {
            color: var(--southlake-blue);
            font-size: 0.78rem;
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            margin-bottom: 0.5rem;
        }

        .portal-section-heading {
            text-align: center;
            margin: 0.35rem 0 1.1rem;
        }

        .portal-section-heading h2 {
            font-size: 2rem;
            color: var(--southlake-blue-dark);
            margin: 0 0 0.25rem;
        }

        .portal-section-heading p {
            color: var(--muted);
            margin: 0;
        }

        .portal-card {
            background: var(--card);
            border: 1px solid var(--line);
            border-radius: 14px;
            padding: 1.65rem;
            height: 360px;
            box-shadow: var(--shadow);
            display: flex;
            flex-direction: column;
            transition: transform 160ms ease, box-shadow 160ms ease, border-color 160ms ease;
        }

        .portal-card:hover {
            transform: translateY(-3px);
            border-color: #afd4df;
            box-shadow: 0 18px 42px rgba(7, 63, 90, 0.12);
        }

        .portal-card h2 {
            font-size: 1.38rem;
            margin: 0 0 0.45rem;
            color: var(--southlake-blue-dark);
        }

        .portal-card p, .portal-card li {
            color: var(--muted);
        }

        .portal-features {
            margin: 0.8rem 0 0;
            padding-left: 1.1rem;
        }

        .portal-features li {
            margin-bottom: 0.38rem;
        }

        .portal-icon {
            width: 52px;
            height: 52px;
            border-radius: 14px;
            display: flex;
            align-items: center;
            justify-content: center;
            margin-bottom: 1rem;
        }

        .portal-icon span {
            font-weight: 850;
            font-size: 0.95rem;
            letter-spacing: 0.02em;
        }

        .patient-icon {
            background: var(--mint);
            color: var(--teal);
        }

        .workforce-icon {
            background: var(--sky);
            color: var(--southlake-blue);
        }

        .login-panel {
            background: var(--card);
            border: 1px solid var(--line);
            border-radius: 14px;
            padding: 1.6rem;
            box-shadow: var(--shadow);
        }

        .split-login-shell {
            max-width: 1180px;
            min-height: calc(100vh - 150px);
            margin: 0.4rem auto 0;
            display: grid;
            grid-template-columns: minmax(0, 1.02fr) minmax(390px, 0.86fr);
            gap: 1.4rem;
            align-items: center;
        }

        .split-login-visual {
            border-radius: 18px;
            overflow: hidden;
            border: 1px solid var(--line);
            box-shadow: var(--shadow);
            background: #ffffff;
            min-height: 540px;
            max-height: 620px;
        }

        .split-login-visual img {
            display: block;
            width: 100%;
            height: 100%;
            min-height: 540px;
            object-fit: cover;
        }

        .split-login-card {
            background: var(--card);
            border: 1px solid var(--line);
            border-radius: 18px 18px 0 0;
            padding: 1.35rem 1.45rem 0.9rem;
            box-shadow: var(--shadow);
        }

        .split-login-card h1 {
            margin: 0 0 0.45rem;
            color: var(--southlake-blue-dark);
            font-size: 1.75rem;
        }

        .split-login-card p {
            margin: 0;
            color: var(--muted);
        }

        div[data-testid="stForm"] {
            border-radius: 0 0 18px 18px;
            border-color: var(--line);
            box-shadow: 0 12px 28px rgba(7, 63, 90, 0.045);
        }

        .login-page-frame {
            max-width: 1180px;
            margin: 1.2rem auto 0;
        }

        div[data-testid="stImage"] img {
            border-radius: 18px;
            border: 1px solid var(--line);
            box-shadow: var(--shadow);
            background: #ffffff;
        }

        .login-card-top {
            background: var(--card);
            border: 1px solid var(--line);
            border-radius: 18px 18px 0 0;
            padding: 1.45rem 1.5rem 0.95rem;
            box-shadow: 0 12px 28px rgba(7, 63, 90, 0.06);
        }

        .login-card-top h1 {
            margin: 0 0 0.45rem;
            color: var(--southlake-blue-dark);
            font-size: 1.75rem;
        }

        .login-card-top p {
            margin: 0;
            color: var(--muted);
        }

        .login-context {
            background: linear-gradient(135deg, #ffffff 0%, #eef8f7 100%);
            border: 1px solid var(--line);
            border-radius: 14px;
            padding: 1.8rem;
            box-shadow: var(--shadow);
        }

        .login-context h1 {
            color: var(--southlake-blue-dark);
            margin: 0 0 0.5rem;
            font-size: 2rem;
        }

        .login-context p, .helper, .muted {
            color: var(--muted);
        }

        .privacy-panel, .notice-panel {
            background: #f6fbfb;
            border: 1px solid #bfdfe2;
            border-radius: 12px;
            padding: 1rem;
        }

        .privacy-panel h3, .notice-panel h3 {
            font-size: 1rem;
            margin: 0 0 0.5rem;
            color: var(--southlake-blue-dark);
        }

        .privacy-panel ul {
            padding-left: 1.1rem;
            margin: 0;
            color: var(--muted);
        }

        .page-shell {
            max-width: 1360px;
            margin: 0 auto;
        }

        .page-title {
            margin: 0.65rem 0 0.25rem;
            font-size: 2rem;
            color: var(--ink);
        }

        .sidebar-profile-card {
            display: grid;
            grid-template-columns: 48px 1fr;
            gap: 0.75rem;
            align-items: center;
            padding: 0.95rem;
            margin-bottom: 0.75rem;
            border-radius: 16px;
            background: linear-gradient(135deg, var(--southlake-blue-dark), var(--southlake-blue) 64%, var(--teal));
            border: 1px solid rgba(255, 255, 255, 0.2);
            box-shadow: 0 14px 28px rgba(7, 63, 90, 0.14);
        }

        .sidebar-avatar {
            width: 48px;
            height: 48px;
            border-radius: 14px;
            background: rgba(255, 255, 255, 0.18);
            color: #ffffff;
            border: 1px solid rgba(255, 255, 255, 0.34);
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 900;
        }

        .sidebar-profile-card h3 {
            margin: 0;
            color: #ffffff;
            font-size: 1rem;
            line-height: 1.15;
        }

        .sidebar-profile-card p {
            margin: 0.15rem 0;
            color: rgba(255, 255, 255, 0.86);
            font-size: 0.88rem;
        }

        .sidebar-profile-card span {
            color: #d8f5f0;
            font-size: 0.78rem;
            font-weight: 800;
        }

        .sidebar-context-card {
            display: flex;
            flex-direction: column;
            gap: 0.16rem;
            padding: 0.75rem 0.85rem;
            margin-bottom: 1rem;
            border-radius: 14px;
            background: #f3fbfc;
            border: 1px solid #cde6ec;
            box-shadow: 0 8px 18px rgba(7, 63, 90, 0.05);
        }

        .sidebar-context-card strong {
            color: var(--southlake-blue-dark);
            font-size: 0.86rem;
        }

        .sidebar-context-card span {
            color: var(--muted);
            font-size: 0.78rem;
        }

        [data-testid="stSidebar"] div[role="radiogroup"] {
            display: flex;
            flex-direction: column;
            gap: 0.22rem;
        }

        [data-testid="stSidebar"] div[role="radiogroup"] label {
            min-height: 42px;
            padding: 0.42rem 0.5rem;
            border-radius: 12px;
            border: 1px solid transparent;
            transition: background 140ms ease, border-color 140ms ease, transform 140ms ease;
        }

        [data-testid="stSidebar"] div[role="radiogroup"] label:hover {
            background: #f3fbfc;
            border-color: #d2e7ed;
            transform: translateX(2px);
        }

        [data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {
            background: linear-gradient(135deg, #eaf5fb, #e8f5f2);
            border-color: #b9dce6;
            box-shadow: 0 8px 18px rgba(7, 63, 90, 0.07);
        }

        .section-copy {
            color: var(--muted);
            margin: 0 0 1.3rem;
            max-width: 950px;
        }

        .hero-banner {
            position: relative;
            min-height: 280px;
            border-radius: 16px;
            overflow: hidden;
            box-shadow: var(--shadow);
            margin-bottom: 1.6rem;
            border: 1px solid var(--line);
            background: var(--southlake-blue-dark);
        }

        .hero-banner img {
            width: 100%;
            height: 320px;
            object-fit: cover;
            display: block;
            filter: saturate(0.95);
        }

        .hero-overlay {
            position: absolute;
            inset: 0;
            background: linear-gradient(90deg, rgba(7, 63, 90, 0.88), rgba(7, 63, 90, 0.34), rgba(7, 63, 90, 0.08));
            display: flex;
            align-items: center;
            padding: 2.1rem;
        }

        .hero-copy {
            color: #ffffff;
            max-width: 620px;
        }

        .hero-copy h1 {
            color: #ffffff;
            font-size: 2.45rem;
            line-height: 1.08;
            margin: 0 0 0.7rem;
        }

        .hero-copy p {
            color: rgba(255, 255, 255, 0.88);
            font-size: 1rem;
            margin: 0;
        }

        .metric-card, .content-card, .kanban-column, .patient-header, .summary-card, .service-card {
            background: var(--card);
            border: 1px solid var(--line);
            border-radius: 12px;
            box-shadow: 0 10px 24px rgba(7, 63, 90, 0.055);
        }

        .metric-card {
            padding: 1.05rem;
            min-height: 118px;
        }

        .metric-label {
            color: var(--muted);
            font-size: 0.75rem;
            text-transform: uppercase;
            font-weight: 800;
            letter-spacing: 0.04em;
        }

        .metric-value {
            color: var(--southlake-blue-dark);
            font-size: 2rem;
            line-height: 1.1;
            font-weight: 850;
            margin-top: 0.4rem;
        }

        .metric-note {
            color: var(--muted);
            font-size: 0.84rem;
            margin-top: 0.4rem;
        }

        .content-card, .summary-card, .service-card {
            padding: 1.1rem;
            height: 100%;
        }

        .content-card h3, .summary-card h3, .service-card h3 {
            margin: 0 0 0.6rem;
            color: var(--southlake-blue-dark);
            font-size: 1.02rem;
        }

        .content-card p, .summary-card p, .service-card p {
            color: var(--muted);
            margin: 0.35rem 0;
        }

        .alert-card {
            min-height: 152px;
            background: #ffffff;
            border-radius: 14px;
            padding: 1.15rem;
            box-shadow: 0 12px 26px rgba(7, 63, 90, 0.06);
            display: grid;
            grid-template-columns: 52px 1fr;
            gap: 0.9rem;
            align-items: center;
            border: 1px solid rgba(215, 228, 234, 0.86);
        }

        .alert-icon {
            width: 52px;
            height: 52px;
            border-radius: 14px;
            display: flex;
            align-items: center;
            justify-content: center;
            background: var(--sky);
            color: var(--southlake-blue);
            font-size: 1.3rem;
            font-weight: 900;
        }

        .alert-title {
            color: var(--southlake-blue-dark);
            font-weight: 850;
            font-size: 1rem;
        }

        .alert-value {
            color: var(--southlake-blue-dark);
            font-size: 2rem;
            font-weight: 900;
            line-height: 1.05;
            margin: 0.28rem 0;
        }

        .alert-helper {
            color: var(--muted);
            font-size: 0.88rem;
        }

        .insight-card {
            background: #ffffff;
            border-radius: 14px;
            padding: 1rem;
            min-height: 142px;
            border: 1px solid rgba(215, 228, 234, 0.86);
            box-shadow: 0 10px 22px rgba(7, 63, 90, 0.05);
        }

        .insight-value {
            font-size: 2rem;
            line-height: 1;
            color: var(--teal);
            font-weight: 900;
            margin-bottom: 0.55rem;
        }

        .insight-title {
            color: var(--southlake-blue-dark);
            font-weight: 850;
            margin-bottom: 0.3rem;
        }

        .insight-helper {
            color: var(--muted);
            font-size: 0.86rem;
        }

        .distribution-row {
            display: grid;
            grid-template-columns: 150px 1fr 48px;
            gap: 0.9rem;
            align-items: center;
            padding: 0.72rem 0;
            border-bottom: 1px solid var(--line);
        }

        .distribution-row:last-child {
            border-bottom: 0;
        }

        .distribution-label {
            display: flex;
            flex-direction: column;
            color: var(--southlake-blue-dark);
        }

        .distribution-label span, .distribution-percent {
            color: var(--muted);
            font-size: 0.84rem;
        }

        .distribution-track, .pathway-track {
            height: 10px;
            background: #edf3f6;
            border-radius: 999px;
            overflow: hidden;
        }

        .distribution-fill {
            height: 100%;
            border-radius: 999px;
            background: linear-gradient(90deg, var(--southlake-blue), var(--teal));
        }

        .pathway-card {
            padding: 1.25rem;
        }

        .pathway-row {
            padding: 0.72rem 0;
            border-bottom: 1px solid var(--line);
        }

        .pathway-row:last-child {
            border-bottom: 0;
        }

        .pathway-top {
            display: flex;
            justify-content: space-between;
            gap: 1rem;
            color: var(--southlake-blue-dark);
            margin-bottom: 0.38rem;
        }

        .pathway-fill {
            height: 100%;
            border-radius: 999px;
        }

        .pathway-good {
            background: var(--green);
        }

        .pathway-watch {
            background: var(--teal);
        }

        .pathway-risk {
            background: var(--amber);
        }

        .pathway-note {
            color: var(--muted);
            font-size: 0.84rem;
            margin-top: 0.3rem;
        }

        .patient-dashboard-hero {
            position: relative;
            border-radius: 18px;
            overflow: hidden;
            border: 1px solid var(--line);
            box-shadow: var(--shadow);
            background: #ffffff;
            margin-bottom: 1.45rem;
        }

        .patient-dashboard-hero img {
            display: block;
            width: 100%;
            height: clamp(220px, 19vw, 280px);
            object-fit: cover;
        }

        .patient-dashboard-overlay {
            position: absolute;
            inset: 0;
            display: flex;
            flex-direction: column;
            justify-content: center;
            padding: 2.1rem;
            background: linear-gradient(90deg, rgba(255,255,255,0.9), rgba(255,255,255,0.72) 36%, rgba(255,255,255,0.12) 68%);
        }

        .patient-dashboard-overlay h1 {
            margin: 0 0 0.45rem;
            color: var(--southlake-blue-dark);
            font-size: clamp(2rem, 3vw, 2.75rem);
            line-height: 1.08;
        }

        .patient-dashboard-overlay p {
            color: var(--muted);
            margin: 0;
            font-size: 1.04rem;
            font-weight: 650;
        }

        .patient-summary-card {
            border-radius: 18px;
            border: 1px solid rgba(215, 228, 234, 0.9);
            min-height: 220px;
            padding: 1.25rem;
            box-shadow: 0 14px 32px rgba(7, 63, 90, 0.07);
            margin-bottom: 1.35rem;
        }

        .coordinator-card {
            background: linear-gradient(135deg, #ffffff, #eef9fb);
            display: flex;
            justify-content: space-between;
            gap: 1rem;
        }

        .next-step-card {
            background: linear-gradient(135deg, #fffdf6, #fff4c9);
        }

        .referral-card {
            background: linear-gradient(135deg, #ffffff, #fff1f1);
            position: relative;
        }

        .patient-card-label {
            color: var(--southlake-blue);
            text-transform: uppercase;
            font-size: 0.75rem;
            letter-spacing: 0.06em;
            font-weight: 850;
            margin-bottom: 0.45rem;
        }

        .patient-summary-card h3 {
            color: var(--southlake-blue-dark);
            margin: 0 0 0.45rem;
            font-size: 1.35rem;
            line-height: 1.18;
        }

        .patient-summary-card p {
            color: var(--muted);
            margin: 0 0 1rem;
        }

        .coordinator-avatar {
            width: 72px;
            height: 72px;
            border-radius: 50%;
            background: linear-gradient(135deg, #ccebe7, #ffffff);
            color: var(--teal);
            border: 1px solid #bfe2dd;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 900;
            flex: 0 0 auto;
        }

        .patient-action-button, .patient-secondary-button {
            border: 1px solid #c7dfe8;
            background: #ffffff;
            color: var(--southlake-blue);
            border-radius: 10px;
            padding: 0.62rem 0.85rem;
            font-weight: 800;
            box-shadow: 0 6px 14px rgba(7, 63, 90, 0.06);
        }

        .patient-secondary-button {
            margin-top: 1rem;
        }

        .patient-status-icon {
            position: absolute;
            right: 1.2rem;
            top: 1.2rem;
            width: 58px;
            height: 58px;
            border-radius: 50%;
            background: #ffdada;
            color: var(--red);
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 900;
            font-size: 1.4rem;
        }

        .patient-dashboard-panel {
            background: #ffffff;
            border: 1px solid rgba(215, 228, 234, 0.9);
            border-radius: 18px;
            padding: 1.2rem;
            box-shadow: 0 14px 32px rgba(7, 63, 90, 0.06);
            margin-bottom: 1.35rem;
        }

        .patient-dashboard-panel h3, .patient-question-card h3 {
            color: var(--southlake-blue-dark);
            margin: 0 0 1rem;
            font-size: 1.05rem;
        }

        .patient-journey-row {
            display: grid;
            grid-template-columns: 46px 1fr;
            gap: 0.9rem;
            position: relative;
            padding: 0.8rem 0;
        }

        .patient-journey-row:not(:last-of-type)::after {
            content: "";
            position: absolute;
            left: 22px;
            top: 50px;
            bottom: -6px;
            width: 2px;
            background: #d7e9ee;
        }

        .patient-journey-icon {
            width: 44px;
            height: 44px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            z-index: 1;
            font-weight: 900;
            border: 1px solid #c7dfe8;
            background: var(--sky);
            color: var(--southlake-blue);
        }

        .patient-journey-row.done .patient-journey-icon {
            background: #eaf6f1;
            color: var(--green);
            border-color: #c3e4d8;
        }

        .patient-journey-row.current .patient-journey-icon {
            background: #fff6df;
            color: var(--amber);
            border-color: #ead292;
        }

        .patient-journey-date {
            color: var(--muted);
            font-size: 0.8rem;
            font-weight: 800;
            margin-bottom: 0.12rem;
        }

        .patient-journey-title {
            color: var(--southlake-blue-dark);
            font-weight: 900;
            margin-bottom: 0.12rem;
        }

        .patient-journey-text {
            color: var(--muted);
            line-height: 1.35;
        }

        .patient-action-row {
            display: grid;
            grid-template-columns: 44px 1fr 20px;
            gap: 0.85rem;
            align-items: center;
            padding: 0.9rem;
            border: 1px solid #edf3f6;
            border-radius: 14px;
            margin-bottom: 0.7rem;
            background: #fbfdfe;
        }

        .patient-action-icon {
            width: 42px;
            height: 42px;
            border-radius: 12px;
            background: var(--sky);
            color: var(--southlake-blue);
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 900;
        }

        .patient-action-row strong {
            color: var(--southlake-blue-dark);
        }

        .patient-action-row p {
            margin: 0.12rem 0 0;
            color: var(--muted);
            font-size: 0.88rem;
        }

        .patient-arrow {
            color: var(--muted);
            font-size: 1.6rem;
        }

        .patient-support-box {
            display: flex;
            justify-content: space-between;
            gap: 1rem;
            align-items: center;
            margin-top: 1rem;
            padding: 1rem;
            background: linear-gradient(135deg, #f0f9fb, #e7f3f8);
            border: 1px solid #c7dfe8;
            border-radius: 16px;
        }

        .patient-support-box strong {
            color: var(--southlake-blue-dark);
        }

        .patient-support-box p {
            color: var(--muted);
            margin: 0.15rem 0 0.65rem;
        }

        .patient-support-actions {
            display: flex;
            gap: 0.5rem;
            flex-wrap: wrap;
        }

        .patient-support-actions span {
            background: #ffffff;
            border: 1px solid #c7dfe8;
            border-radius: 999px;
            color: var(--southlake-blue);
            font-weight: 800;
            font-size: 0.82rem;
            padding: 0.25rem 0.65rem;
        }

        .support-icon {
            width: 58px;
            height: 58px;
            border-radius: 50%;
            background: var(--southlake-blue);
            color: #ffffff;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.5rem;
            font-weight: 900;
            flex: 0 0 auto;
        }

        .patient-question-card {
            background: #fffefa;
            border: 1px solid #e9dfc7;
            border-radius: 18px;
            padding: 1.05rem 1.2rem;
            box-shadow: 0 10px 22px rgba(7, 63, 90, 0.04);
        }

        .patient-question-card p {
            color: var(--muted);
            margin: 0;
        }

        .patient-feature-card {
            background: #ffffff;
            border: 1px solid rgba(215, 228, 234, 0.9);
            border-radius: 18px;
            padding: 1.35rem;
            box-shadow: 0 14px 32px rgba(7, 63, 90, 0.065);
            margin-bottom: 1.25rem;
        }

        .patient-feature-card h2 {
            color: var(--southlake-blue-dark);
            margin: 0 0 0.45rem;
            font-size: 1.65rem;
            line-height: 1.12;
        }

        .patient-feature-card p {
            color: var(--muted);
            margin: 0.45rem 0 0.75rem;
            line-height: 1.45;
        }

        .appointment-feature-card {
            background: linear-gradient(135deg, #ffffff 0%, #eef9fb 100%);
        }

        .referral-feature-card {
            background: linear-gradient(135deg, #ffffff 0%, #fff8e6 100%);
        }

        .contact-feature-card {
            background: linear-gradient(135deg, #ffffff 0%, #f0f9fb 100%);
        }

        .patient-mini-panel {
            min-height: 0;
            margin-bottom: 1rem;
        }

        .patient-mini-panel p {
            color: var(--muted);
            margin: 0.2rem 0 0.8rem;
        }

        .patient-check-list {
            margin: 0;
            padding-left: 1.1rem;
            color: var(--muted);
        }

        .patient-check-list li {
            margin-bottom: 0.45rem;
        }

        .patient-list-card {
            display: grid;
            grid-template-columns: 72px minmax(0, 1fr) auto;
            gap: 1rem;
            align-items: center;
            background: #ffffff;
            border: 1px solid rgba(215, 228, 234, 0.9);
            border-radius: 18px;
            padding: 1rem;
            box-shadow: 0 10px 24px rgba(7, 63, 90, 0.05);
            margin-bottom: 0.85rem;
        }

        .patient-list-card h3 {
            color: var(--southlake-blue-dark);
            margin: 0 0 0.25rem;
            font-size: 1.05rem;
        }

        .patient-list-card p {
            color: var(--muted);
            margin: 0.18rem 0;
        }

        .patient-date-tile {
            width: 64px;
            height: 64px;
            border-radius: 16px;
            background: var(--sky);
            color: var(--southlake-blue);
            border: 1px solid #c4dfec;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            text-transform: uppercase;
            font-weight: 850;
        }

        .patient-date-tile span {
            font-size: 0.78rem;
            letter-spacing: 0.06em;
        }

        .patient-date-tile strong {
            font-size: 1.45rem;
            line-height: 1;
        }

        .patient-list-actions {
            display: flex;
            gap: 0.45rem;
            flex-wrap: wrap;
            justify-content: flex-end;
        }

        .patient-list-actions span {
            background: #ffffff;
            border: 1px solid #c7dfe8;
            border-radius: 999px;
            color: var(--southlake-blue);
            font-weight: 800;
            font-size: 0.82rem;
            padding: 0.35rem 0.72rem;
            white-space: nowrap;
        }

        .contact-profile-row {
            display: flex;
            align-items: center;
            gap: 1rem;
            margin-bottom: 0.8rem;
        }

        .contact-profile-row h2 {
            margin-bottom: 0.12rem;
        }

        .contact-profile-row p {
            margin: 0;
        }

        .patient-quick-card {
            min-height: 150px;
            background: #ffffff;
            border: 1px solid rgba(215, 228, 234, 0.9);
            border-radius: 16px;
            padding: 1rem;
            box-shadow: 0 10px 24px rgba(7, 63, 90, 0.05);
            margin-bottom: 1rem;
        }

        .patient-quick-card h3 {
            color: var(--southlake-blue-dark);
            margin: 0 0 0.4rem;
            font-size: 1rem;
        }

        .patient-quick-card p {
            color: var(--muted);
            margin: 0;
            line-height: 1.42;
        }

        .patient-message-row {
            display: grid;
            grid-template-columns: 130px 1fr 88px;
            gap: 0.85rem;
            align-items: center;
            border-top: 1px solid var(--line);
            padding: 0.8rem 0;
            color: var(--muted);
        }

        .patient-message-row:first-of-type {
            border-top: 0;
        }

        .patient-message-row strong {
            color: var(--southlake-blue-dark);
        }

        .patient-message-row em {
            color: var(--muted);
            font-style: normal;
            text-align: right;
            font-size: 0.86rem;
        }

        .recommendation-card,
        .appointment-visibility-card {
            background: linear-gradient(135deg, #ffffff, #f6fbfb);
            border: 1px solid rgba(215, 228, 234, 0.95);
            border-radius: 18px;
            padding: 1rem;
            box-shadow: 0 12px 26px rgba(7, 63, 90, 0.055);
            margin-bottom: 1rem;
        }

        .recommendation-card h3,
        .appointment-visibility-card h3 {
            margin: 0 0 0.45rem;
            color: var(--southlake-blue-dark);
            font-size: 1.08rem;
        }

        .recommendation-card p,
        .appointment-visibility-card p {
            color: var(--muted);
            margin: 0.35rem 0;
        }

        .morning-priority-row,
        .partner-update-row {
            display: grid;
            grid-template-columns: 128px 1fr;
            gap: 0.85rem;
            align-items: start;
            border-top: 1px solid var(--line);
            padding: 0.75rem 0;
            color: var(--muted);
        }

        .morning-priority-row:first-of-type,
        .partner-update-row:first-of-type {
            border-top: 0;
        }

        .morning-priority-row strong,
        .partner-update-row strong {
            color: var(--southlake-blue-dark);
        }

        .badge {
            display: inline-flex;
            align-items: center;
            min-height: 24px;
            padding: 0.2rem 0.58rem;
            border-radius: 999px;
            font-size: 0.74rem;
            font-weight: 800;
            border: 1px solid transparent;
            white-space: nowrap;
            margin-right: 0.28rem;
            margin-bottom: 0.25rem;
        }

        .badge-blue { background: var(--sky); color: #1f6383; border-color: #c4dfec; }
        .badge-teal { background: var(--mint); color: #126e69; border-color: #bfe2dd; }
        .badge-green { background: #eaf6f1; color: var(--green); border-color: #c3e4d8; }
        .badge-amber { background: #fff6df; color: var(--amber); border-color: #ead292; }
        .badge-red { background: #fbeded; color: var(--red); border-color: #e6c1c1; }
        .badge-gray { background: #eef3f5; color: #526977; border-color: #dae5ea; }

        .patient-header {
            padding: 1.35rem;
            margin-bottom: 1.1rem;
            border-left: 6px solid var(--southlake-blue);
        }

        .patient-header h2 {
            margin: 0 0 0.55rem;
            font-size: 1.75rem;
            color: var(--southlake-blue-dark);
        }

        .registry-privacy-note {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 1rem;
            background: linear-gradient(135deg, #ffffff, #f0f9fb);
            border: 1px solid #cde6ec;
            border-radius: 14px;
            padding: 0.85rem 1rem;
            box-shadow: 0 10px 22px rgba(7, 63, 90, 0.045);
            margin-bottom: 1.1rem;
        }

        .registry-privacy-note strong {
            color: var(--southlake-blue-dark);
            white-space: nowrap;
        }

        .registry-privacy-note span {
            color: var(--muted);
            font-size: 0.9rem;
        }

        .registry-summary-grid {
            display: grid;
            grid-template-columns: repeat(4, minmax(0, 1fr));
            gap: 1rem;
            margin: 1.2rem 0;
        }

        .registry-summary-card {
            background: #ffffff;
            border: 1px solid rgba(215, 228, 234, 0.95);
            border-radius: 16px;
            padding: 1rem;
            box-shadow: 0 12px 26px rgba(7, 63, 90, 0.055);
        }

        .registry-summary-card span {
            display: block;
            color: var(--muted);
            font-size: 0.76rem;
            font-weight: 850;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            margin-bottom: 0.48rem;
        }

        .registry-summary-card strong {
            color: var(--southlake-blue-dark);
            font-size: 1.9rem;
            line-height: 1;
        }

        .registry-summary-card p {
            color: var(--muted);
            margin: 0.48rem 0 0;
            font-size: 0.86rem;
        }

        .registry-results-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 1rem;
            margin: 1.25rem 0 0.7rem;
        }

        .registry-results-header h3 {
            color: var(--southlake-blue-dark);
            margin: 0;
            font-size: 1.2rem;
        }

        .registry-results-header p {
            color: var(--muted);
            margin: 0.18rem 0 0;
        }

        .registry-results-header span {
            background: var(--mint);
            color: var(--teal);
            border: 1px solid #bfe2dd;
            border-radius: 999px;
            padding: 0.34rem 0.72rem;
            font-size: 0.78rem;
            font-weight: 850;
            white-space: nowrap;
        }

        .registry-record-card {
            background: #ffffff;
            border: 1px solid rgba(215, 228, 234, 0.95);
            border-left: 6px solid var(--southlake-blue);
            border-radius: 18px;
            padding: 1.05rem 1.1rem;
            box-shadow: 0 14px 30px rgba(7, 63, 90, 0.06);
            margin: 0.85rem 0 0.55rem;
        }

        .registry-record-top {
            display: flex;
            align-items: flex-start;
            justify-content: space-between;
            gap: 1rem;
            margin-bottom: 0.95rem;
        }

        .registry-id {
            color: var(--southlake-blue-dark);
            font-size: 1.38rem;
            font-weight: 900;
            line-height: 1.08;
        }

        .registry-subline {
            color: var(--muted);
            margin-top: 0.26rem;
            font-size: 0.9rem;
        }

        .registry-badges {
            text-align: right;
            max-width: 48%;
        }

        .registry-record-grid {
            display: grid;
            grid-template-columns: repeat(4, minmax(0, 1fr));
            gap: 0.75rem;
        }

        .registry-field {
            background: #f8fbfc;
            border: 1px solid #edf3f6;
            border-radius: 13px;
            padding: 0.78rem;
            min-height: 92px;
        }

        .registry-field span {
            display: block;
            color: var(--muted);
            font-size: 0.72rem;
            font-weight: 850;
            letter-spacing: 0.04em;
            text-transform: uppercase;
            margin-bottom: 0.34rem;
        }

        .registry-field strong {
            color: var(--southlake-blue-dark);
            font-size: 0.94rem;
            line-height: 1.28;
        }

        .coordinator-summary-panel {
            background: #ffffff;
            border: 1px solid rgba(215, 228, 234, 0.95);
            border-radius: 20px;
            padding: 1.1rem;
            box-shadow: 0 16px 34px rgba(7, 63, 90, 0.065);
            margin: 1.1rem 0 1.35rem;
        }

        .coordinator-owner-card {
            display: grid;
            grid-template-columns: 78px 1fr;
            gap: 1rem;
            align-items: center;
            padding: 1rem;
            border-radius: 18px;
            background: linear-gradient(135deg, #eef9fb, #ffffff);
            border: 1px solid #cde6ec;
            margin-bottom: 1rem;
        }

        .coordinator-avatar-large {
            width: 76px;
            height: 76px;
            border-radius: 22px;
            background: linear-gradient(135deg, var(--southlake-blue), var(--teal));
            color: #ffffff;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.35rem;
            font-weight: 950;
            box-shadow: 0 10px 22px rgba(7, 63, 90, 0.18);
        }

        .coordinator-owner-card h3 {
            margin: 0 0 0.3rem;
            color: var(--southlake-blue-dark);
            font-size: 1.55rem;
            line-height: 1.12;
        }

        .coordinator-owner-card p {
            color: var(--muted);
            margin: 0 0 0.6rem;
        }

        .coordination-summary-grid {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 0.85rem;
        }

        .coordination-summary-item {
            background: #fbfdfe;
            border: 1px solid #edf3f6;
            border-radius: 16px;
            padding: 0.95rem;
            min-height: 128px;
        }

        .coordination-summary-item span,
        .coordination-next-action span {
            display: block;
            color: var(--muted);
            font-size: 0.74rem;
            font-weight: 850;
            letter-spacing: 0.05em;
            text-transform: uppercase;
            margin-bottom: 0.4rem;
        }

        .coordination-summary-item strong {
            display: block;
            color: var(--southlake-blue-dark);
            font-size: 1.12rem;
            line-height: 1.2;
        }

        .coordination-summary-item p {
            color: var(--muted);
            margin: 0.52rem 0 0;
        }

        .coordination-next-action {
            margin-top: 0.85rem;
            background: linear-gradient(135deg, #fffdf6, #fff7dc);
            border: 1px solid #ead292;
            border-radius: 16px;
            padding: 0.95rem;
        }

        .coordination-next-action strong {
            color: var(--southlake-blue-dark);
            font-size: 1.05rem;
            line-height: 1.3;
        }

        .timeline {
            background: #ffffff;
            border: 1px solid var(--line);
            border-radius: 12px;
            padding: 0.45rem 1rem;
            box-shadow: 0 10px 24px rgba(7, 63, 90, 0.04);
        }

        .timeline-row {
            display: grid;
            grid-template-columns: 44px 1fr;
            gap: 0.75rem;
            position: relative;
            padding: 0.9rem 0;
        }

        .timeline-row:not(:last-child)::after {
            content: "";
            position: absolute;
            left: 21px;
            top: 48px;
            bottom: -4px;
            width: 2px;
            background: #c9e1e6;
        }

        .timeline-icon {
            width: 42px;
            height: 42px;
            border-radius: 50%;
            background: var(--sky);
            color: var(--southlake-blue);
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 850;
            border: 1px solid #c4dfec;
            z-index: 1;
        }

        .timeline-meta {
            color: var(--muted);
            font-size: 0.8rem;
            font-weight: 750;
        }

        .timeline-title {
            color: var(--southlake-blue-dark);
            font-weight: 850;
            margin-top: 0.12rem;
        }

        .timeline-detail {
            color: var(--muted);
            margin-top: 0.16rem;
        }

        .timeline-ownership {
            display: flex;
            flex-wrap: wrap;
            gap: 0.45rem 0.75rem;
            margin-top: 0.45rem;
        }

        .timeline-ownership span {
            background: #f3fbfc;
            border: 1px solid #d2e7ed;
            border-radius: 999px;
            color: var(--muted);
            padding: 0.28rem 0.62rem;
            font-size: 0.8rem;
        }

        .kanban-column {
            padding: 0.9rem;
            margin-bottom: 0.75rem;
        }

        .kanban-column h3 {
            margin: 0 0 0.85rem;
            font-size: 1rem;
            color: var(--southlake-blue-dark);
        }

        .kanban-card {
            background: #ffffff;
            border: 1px solid var(--line);
            border-radius: 10px;
            padding: 0.9rem;
            min-height: 185px;
            margin-bottom: 0.8rem;
            box-shadow: 0 8px 18px rgba(7, 63, 90, 0.05);
        }

        .kanban-card h4 {
            margin: 0 0 0.5rem;
            color: var(--southlake-blue-dark);
            font-size: 0.98rem;
        }

        .kanban-card p {
            color: var(--muted);
            margin: 0.32rem 0;
            font-size: 0.88rem;
        }

        .task-summary-card {
            background: #ffffff;
            border: 1px solid var(--line);
            border-radius: 14px;
            padding: 1rem;
            min-height: 126px;
            box-shadow: 0 12px 28px rgba(7, 63, 90, 0.06);
            border-top: 4px solid var(--southlake-blue);
        }

        .task-summary-card span {
            display: block;
            color: var(--muted);
            font-size: 0.78rem;
            font-weight: 850;
            text-transform: uppercase;
            letter-spacing: 0.04em;
        }

        .task-summary-card strong {
            display: block;
            color: var(--southlake-blue-dark);
            font-size: 2rem;
            line-height: 1.1;
            margin-top: 0.35rem;
        }

        .task-summary-card p {
            color: var(--muted);
            margin: 0.45rem 0 0;
            font-weight: 650;
        }

        .task-summary-red {
            border-top-color: #b84e52;
        }

        .task-summary-amber {
            border-top-color: #bd8b24;
        }

        .task-summary-green {
            border-top-color: #2f8b68;
        }

        .task-toolbar-card {
            margin: 1.25rem 0 0.7rem;
            background: linear-gradient(135deg, #ffffff, #eef9fb);
            border: 1px solid #cfe4ea;
            border-radius: 14px;
            padding: 1rem 1.1rem;
            box-shadow: 0 10px 22px rgba(7, 63, 90, 0.05);
        }

        .task-toolbar-card strong {
            display: block;
            color: var(--southlake-blue-dark);
            font-size: 1.05rem;
        }

        .task-toolbar-card span {
            color: var(--muted);
            font-weight: 650;
        }

        .task-row-card {
            display: grid;
            grid-template-columns: minmax(0, 1fr) 210px;
            gap: 1rem;
            align-items: stretch;
            background: #ffffff;
            border: 1px solid var(--line);
            border-radius: 14px;
            padding: 1rem;
            margin-top: 0.75rem;
            box-shadow: 0 10px 24px rgba(7, 63, 90, 0.045);
        }

        .task-row-title {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 0.75rem;
            flex-wrap: wrap;
        }

        .task-row-title strong,
        .task-row-main h3 {
            color: var(--southlake-blue-dark);
        }

        .task-row-main h3 {
            margin: 0.55rem 0 0.35rem;
            font-size: 1.05rem;
        }

        .task-row-main p {
            color: var(--muted);
            margin: 0;
            line-height: 1.45;
        }

        .task-row-meta {
            display: grid;
            grid-template-columns: 1fr;
            align-content: center;
            background: #f6fafb;
            border: 1px solid #dcecf0;
            border-radius: 12px;
            padding: 0.75rem;
        }

        .task-row-meta span {
            color: var(--muted);
            font-size: 0.72rem;
            font-weight: 850;
            text-transform: uppercase;
            letter-spacing: 0.04em;
        }

        .task-row-meta strong {
            color: var(--southlake-blue-dark);
            margin-bottom: 0.5rem;
        }

        .service-filter-callout {
            margin: 1.05rem 0 0.45rem;
            background: #eaf7fa;
            border: 1px solid #bcdfe8;
            border-left: 5px solid var(--southlake-blue);
            border-radius: 14px;
            padding: 0.9rem 1rem;
            box-shadow: 0 10px 22px rgba(7, 63, 90, 0.05);
        }

        .service-filter-callout strong {
            display: block;
            color: var(--southlake-blue-dark);
            font-size: 1rem;
        }

        .service-filter-callout span {
            color: var(--muted);
            font-weight: 650;
        }

        .activity-item {
            border-bottom: 1px solid var(--line);
            padding: 0.7rem 0;
        }

        .activity-item:last-child {
            border-bottom: 0;
        }

        div[data-testid="stDataFrame"] {
            border: 1px solid var(--line);
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 8px 20px rgba(7, 63, 90, 0.04);
        }

        .stButton > button {
            border-radius: 9px;
            border: 1px solid #bfd9e3;
            color: var(--southlake-blue-dark);
            font-weight: 750;
            min-height: 44px;
            transition: transform 140ms ease, box-shadow 140ms ease, border-color 140ms ease;
        }

        .stButton > button:hover {
            transform: translateY(-1px);
            border-color: var(--southlake-blue);
            box-shadow: 0 8px 18px rgba(7, 63, 90, 0.12);
        }

        .stButton > button[kind="primary"] {
            background: var(--southlake-blue);
            border-color: var(--southlake-blue);
            color: white;
        }

        @media (max-width: 900px) {
            .split-login-shell {
                display: block;
                min-height: auto;
            }

            .split-login-visual {
                min-height: auto;
                max-height: none;
                margin-bottom: 1rem;
            }

            .split-login-visual img {
                min-height: 240px;
                height: auto;
            }

            .hero-copy h1 {
                font-size: 2rem;
            }

            .portal-card {
                height: auto;
                min-height: 330px;
            }

            .patient-list-card {
                grid-template-columns: 1fr;
            }

            .patient-list-actions {
                justify-content: flex-start;
            }

            .patient-message-row {
                grid-template-columns: 1fr;
            }

            .patient-message-row em {
                text-align: left;
            }

            .registry-summary-grid,
            .registry-record-grid,
            .coordination-summary-grid {
                grid-template-columns: 1fr;
            }

            .registry-record-top,
            .registry-privacy-note {
                flex-direction: column;
                align-items: flex-start;
            }

            .registry-badges {
                text-align: left;
                max-width: 100%;
            }

            .task-row-card {
                grid-template-columns: 1fr;
            }
        }
        </style>
        """,
    )
