PROFILE = {
    "name": "Akebu Simasiku",
    "short_name": "Akebu",
    "headline": "Data Engineer & Power BI Developer",
    "subheadline": "Microsoft Fabric Certified Engineer · MSc AI Candidate · Turning messy multi-source data into reliable, decision-ready systems.",
    "location": "Lusaka, Zambia · Open to Global Remote",
    "availability": "Available for Remote Data Engineering & BI Roles",
    "email": "asimasiku999@gmail.com",
    "github_url": "https://github.com/akebu6",
    # Update these two URLs with your exact LinkedIn and X/Twitter profile links:
    "linkedin_url": "https://www.linkedin.com/",
    "twitter_url": "https://x.com/",
    "resume_path": "assets/Akebu_Simasiku_Resume.pdf",
    "resume_drive_url": "https://drive.google.com/file/d/1qku5IupTzbu2CIRnLhbB7m9rFEaaI95M/view?usp=sharing",
}

IMPACT_METRICS = [
    ("Manual Effort Cut", "85%", "Automated extraction & pipelines", "pill-cyan"),
    ("Report Turnaround", "7d → <5m", "End-to-end pipeline automation", "pill-indigo"),
    ("Data Discrepancy", "<1%", "Cross-system validation", "pill-green"),
    ("Annual Hours Saved", "1,800+", "6 junior devs mentored", "pill-pink"),
]

PILLARS = [
    {
        "title": "BI & Semantic Modeling",
        "accent": "cyan",
        "desc": "10+ client-critical Power BI dashboards backed by clean star schemas, optimized DAX measures, Power Query transforms, and fast SQL views.",
    },
    {
        "title": "Cloud ETL & Automation",
        "accent": "indigo",
        "desc": "Production pipelines in Microsoft Fabric, Azure Data Factory, Azure SQL, Python, and PySpark—replacing fragile manual reconciliation with repeatable automation.",
    },
    {
        "title": "AI/ML & Engineering Leadership",
        "accent": "pink",
        "desc": "Hands-on OCR/NLP document workflows, ML prototyping (Keras/TensorFlow), Git/Azure DevOps CI/CD, and mentoring junior engineers to ship cleaner code.",
    },
]

EXPERIENCE = [
    {
        "company": "The Zig Group, Inc.",
        "role": "Data Engineer & Consultant",
        "period": "Jul 2024 – Present",
        "location": "Seattle, USA (Remote)",
        "accent": "cyan",
        "highlights": [
            "Designed, built, and maintained <b>10+ client-critical Power BI dashboards</b> (Sales & Labor, Express Score Card, Service Attachment, Repair/Tekmetric, Fleet, Customer Metrics) integrating SQL Server, Azure Data Factory, and operational systems.",
            "Optimized Power BI semantic models, DAX measures, Power Query transformations, and SQL stored procedures/views to speed up performance and eliminate manual reconciliation.",
            "Partnered with business and technical stakeholders to reconcile Power BI, SQL Server, PMA, and DRB—cutting cross-system discrepancies to <b>below 1%</b>.",
            "Automated end-to-end reporting pipelines for SEC 10-K filings and CLV metrics using Power BI, ADF, SQL Server, OCR, and NLP: <b>+70% efficiency</b>, <b>−85% manual extraction</b>, and <b>7 days → under 5 minutes</b> turnaround.",
            "Introduced structured data validation, modular SQL, documentation, and version-controlled deployments via Git/Azure DevOps, cutting deployment effort by <b>40%</b>.",
            "Mentored <b>6 junior developers</b> on analytics, Power BI/data engineering best practices, and automation while delivering solutions saving <b>1,800+ hours annually</b>.",
        ],
        "tags": ["Power BI", "DAX", "Microsoft Fabric", "Azure Data Factory", "SQL Server", "Python", "OCR / NLP", "Azure DevOps"],
    },
    {
        "company": "Lupiya Financial Services Limited",
        "role": "Data & Software Engineer",
        "period": "Aug 2025 – Nov 2025",
        "location": "Lusaka, Zambia",
        "accent": "indigo",
        "highlights": [
            "Developed and maintained core software applications and internal tools, boosting reliability and performance by <b>over 25%</b>.",
            "Designed and implemented cloud-based ETL data pipelines for analytics and reporting, enabling real-time insights and cutting manual processing time by <b>40%</b>.",
            "Provided cross-department technical support, managing deployments and maintaining <b>99% uptime</b> for business-critical applications.",
        ],
        "tags": ["SQL", "Python", "Cloud ETL", "Software Engineering", "Deployments"],
    },
    {
        "company": "Just Tap Payments Limited",
        "role": "Software Developer (Founding MVP Team)",
        "period": "Dec 2023 – Aug 2024",
        "location": "Lusaka, Zambia",
        "accent": "green",
        "highlights": [
            "Automated consumer outreach with a filtering script that emailed qualified applicants with <b>100% delivery accuracy</b> and zero manual errors.",
            "Drove full-lifecycle delivery—requirements, system design, coding, testing, deployment, and docs—for the founding MVP engineering team.",
            "Led end-to-end delivery across two consumer-facing projects, coordinating dev, QA, and stakeholder feedback cycles.",
        ],
        "tags": ["Python", "Automation", "Full-Lifecycle Delivery", "QA", "MVP Execution"],
    },
    {
        "company": "International Catrobat Association",
        "role": "Associate Developer · Google Summer of Code (GSoC)",
        "period": "May 2022 – Sep 2022",
        "location": "Graz, Austria (Remote)",
        "accent": "amber",
        "highlights": [
            "Selected for <b>Google Summer of Code (GSoC)</b>; refactored automated test suites from Java to Kotlin to modernize the open-source codebase and improve maintainability.",
        ],
        "tags": ["GSoC", "Open Source", "Kotlin", "Java", "Testing"],
    },
    {
        "company": "DevBytes",
        "role": "Technical Writer",
        "period": "Jan 2022 – May 2022",
        "location": "Gurgaon, India (Remote)",
        "accent": "pink",
        "highlights": [
            "Authored clear, concise technical pieces on Kotlin and Android development, distilling complex concepts for developer audiences.",
        ],
        "tags": ["Technical Writing", "Kotlin", "Android", "Developer Education"],
    },
]

PROJECTS = [
    {
        "title": "Automated SEC 10-K & CLV Reporting Pipeline",
        "category": "Data Engineering",
        "image": None,
        "summary": "Enterprise pipeline turning unstructured SEC 10-K filings and operational data into decision-ready CLV metrics and dashboards. Replaced a 7-day manual workflow with an automated run under 5 minutes.",
        "impact": "−85% manual extraction · +70% efficiency · 7 days → <5 min",
        "stack": ["Power BI", "Azure Data Factory", "SQL Server", "OCR", "NLP"],
        "link_label": None,
        "link_url": None,
    },
    {
        "title": "Biosense — ML Plant Monitoring System",
        "category": "AI / ML",
        "image": None,
        "summary": "Intelligent indoor plant health platform combining real-time humidity, temperature, and soil moisture sensors with Keras/TensorFlow models (>90% accuracy) and a scalable backend.",
        "impact": ">90% detection accuracy · Real-time IoT ingestion",
        "stack": ["Python", "Keras", "TensorFlow", "Node.js", "TypeScript", "PostgreSQL", "Prisma"],
        "link_label": None,
        "link_url": None,
    },
    {
        "title": "EcoRead — Climate Text Analytics",
        "category": "Data Analytics",
        "image": "images/ecoread_logo.png",
        "summary": "Interactive NLP web app exploring climate-change text datasets to uncover recurring themes, sentiment, and actionable insights with dynamic Plotly visuals.",
        "impact": "Live deployed Streamlit app · Interactive NLP",
        "stack": ["Streamlit", "NLTK", "Pandas", "Plotly"],
        "link_label": "Open Live App",
        "link_url": "https://ecoread.streamlit.app/",
    },
    {
        "title": "HackStorm — Hackathon Resource Hub",
        "category": "Web & AI",
        "image": "images/hackstorm_home.jpeg",
        "summary": "One-stop hub helping hackathon builders brainstorm ideas and discover curated tutorials, tools, and project resources faster.",
        "impact": "Rapid AI-assisted discovery",
        "stack": ["Streamlit", "OpenAI API", "YouTube API"],
        "link_label": "GitHub Profile",
        "link_url": "https://github.com/akebu6",
    },
]

SKILL_GROUPS = {
    "BI & Analytics": [
        "Power BI", "DAX", "Power Query", "Interactive Reporting",
        "Performance Optimization", "Microsoft Excel (Advanced)",
    ],
    "Data Modeling & Quality": [
        "Semantic Data Modeling", "KPI & Metrics Design", "Data Cleaning",
        "Data Manipulation", "Cross-System Validation",
    ],
    "SQL & Databases": [
        "SQL Server (T-SQL)", "Stored Procedures & Views", "Query Tuning",
        "Azure SQL Database", "PostgreSQL", "MongoDB",
    ],
    "ETL, Cloud & Automation": [
        "Microsoft Fabric", "Azure Data Factory", "Azure Dataflows",
        "ETL Pipelines", "Python", "PySpark", "R",
    ],
    "AI / ML & App Dev": [
        "TensorFlow / Keras", "OCR & NLP", "Streamlit",
        "Node.js & TypeScript", "Prisma", "Kotlin",
    ],
    "Collaboration & DevOps": [
        "Azure DevOps", "Git", "GitHub", "CI/CD", "Technical Writing",
    ],
}

EDUCATION = [
    {
        "degree": "Master of Science in Artificial Intelligence",
        "school": "The ZCAS University",
        "period": "Expected Sep 2027",
        "note": "Deepening applied AI, machine learning, and intelligent systems alongside full-time data engineering.",
    },
    {
        "degree": "Bachelor of Science in Software Engineering",
        "school": "Zambia University College of Technology",
        "period": "Graduated Dec 2023",
        "note": "GPA: 4.76 / 5.0",
    },
]

CERTIFICATIONS = [
    ("Microsoft Fabric Certified Engineer", "Microsoft", "pill-cyan"),
    ("IBM Data Science Professional Certificate", "Coursera", "pill-indigo"),
    ("Mathematics for ML and Data Science", "Coursera", "pill-pink"),
    ("Google Data Analytics Professional Certificate", "Coursera", "pill-green"),
]
