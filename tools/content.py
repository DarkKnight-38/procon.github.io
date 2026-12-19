"""Site content, taken only from Procon's own material: the brand guidelines,
the visiting card and the existing website. Items marked [ ] are placeholders
waiting for information from Procon. Figures marked * are subject to verification.
"""

STAGES = [
    {
        "num": "01", "letter": "E", "name": "Engineering", "verb": "Engineer", "id": "engineer",
        "short": "Design coordination, constructability and execution planning before work reaches site.",
        "text": "Every project starts with engineering coordination. Civil, structural and MEP design are integrated early, with value engineering and constructability reviews, so issues are solved on drawings rather than on site.",
        "chips": ["Kick-off & inputs", "Design & approvals", "GA & fabrication drawings", "Value engineering", "Constructability review"],
        "img": "peb-design-bim.jpg", "alt": "Steel building frame model",
    },
    {
        "num": "02", "letter": "P", "name": "Procurement", "verb": "Procure", "id": "procure",
        "short": "Vendor and material planning, purchase orders, expediting and inspection of incoming materials.",
        "text": "Vendors and materials are planned against the programme. Purchase orders, expediting, incoming material inspection and logistics are managed so the right material reaches site on time, with fabrication coordinated through the group's PEB division.",
        "chips": ["Vendor & material planning", "Purchase orders & expediting", "Incoming material QA", "Logistics", "Fabrication"],
        "img": "peb-manufacturing.jpg", "alt": "Steel fabrication bay with overhead cranes",
    },
    {
        "num": "03", "letter": "C", "name": "Construction", "verb": "Construct", "id": "construct",
        "short": "Safe, systematic execution of civil, structural and MEP works through to handover.",
        "text": "Civil, structural and MEP works are executed by one coordinated team, with daily progress monitoring, quality checks at every level, testing, commissioning and a documented handover.",
        "chips": ["Site execution", "MEP installation", "Testing & snag closure", "Commissioning", "Handover"],
        "img": "civil-flooring.jpg", "alt": "Completed industrial shed interior with polished floor",
    },
]

REASONS = [
    ("Integrated Capability", "Engineering, procurement, construction and project coordination managed as connected workstreams.", "Civil, PEB and steel, composite and MEP under one EPC framework."),
    ("Manufacturing Strength", "Access to structural steel and PEB manufacturing capabilities within the wider group ecosystem.", "Metalscope India Pvt Ltd, the group's PEB division."),
    ("Engineering-led Execution", "Constructability and execution considerations are incorporated early to reduce avoidable site issues.", "Value engineering and constructability review at design stage."),
    ("Project Controls", "Structured monitoring of schedule, procurement, quality, safety, cost and progress.", "Daily progress monitoring and QA/QC inspections on site."),
    ("Industrial Focus", "Experience across manufacturing, life sciences and other industrial environments.", "Projects for SAFETAB Life Sciences, Sai Nadha Plastics and Schwing Stetter."),
    ("Single Accountability", "One delivery partner coordinating the project from engineering through handover.", "One contract, one team, one point of contact."),
]

PROJECTS = [
    {
        "slug": "safetab-life-sciences", "client": "SAFETAB Life Sciences", "type": "G+3 industrial facility",
        "sector": "Life sciences", "sector_key": "life-sciences",
        "scope": "Structural steel and building works", "status": "Completed", "status_key": "completed",
        "credential_label": "Key credential", "credential": "Completed in 75 days*",
        "img": "project-safetab.jpg", "alt": "SAFETAB Life Sciences G+3 facility: finished building and steel frame during construction",
        "caps": ["peb-structural-steel"],
    },
    {
        "slug": "sai-nadha-plastics", "client": "Sai Nadha Plastics", "type": "Industrial manufacturing facility",
        "sector": "Industrial manufacturing", "sector_key": "manufacturing",
        "scope": "PEB, roofing and cladding", "status": "Under progress", "status_key": "in-progress",
        "credential_label": "Project value", "credential": "Rs 10 Cr*",
        "img": "project-sainadha.jpg", "alt": "Sai Nadha Plastics manufacturing facility, aerial view of the PEB building",
        "caps": ["peb-structural-steel"],
    },
    {
        "slug": "schwing-stetter", "client": "Schwing Stetter", "type": "Heavy industrial facilities",
        "sector": "Heavy industrial", "sector_key": "heavy-industrial",
        "scope": "Structural systems and crane-support infrastructure", "status": "Completed", "status_key": "completed",
        "credential_label": "Key credential", "credential": "2 buildings, 16 EOT + 24 semi-gantry cranes*",
        "img": "project-schwingstetter.jpg", "alt": "Schwing Stetter heavy industrial buildings: steel frames under erection and a finished shed",
        "caps": ["peb-structural-steel"],
    },
]

PROCESS = [
    ("Kick-off & Inputs", "E", "Project kick-off meeting, understanding scope, objectives and deliverables.", ["Collection of drawings, data and site information", "Resource planning and mobilisation plan"]),
    ("Design & Approvals", "E", "Engineering coordination: civil, structural and MEP design integration.", ["GA and fabrication drawings, authority coordination", "Value engineering and constructability review"]),
    ("Procurement", "P", "Vendor and material planning, purchase orders and expediting.", ["Inspection and QA of incoming materials", "Logistics and on-time delivery management"]),
    ("Fabrication / Civil Works", "P · C", "Shop fabrication as per drawings and standards, with quality control at every stage.", ["Civil works including foundations, flooring and roads"]),
    ("Site Execution", "C", "Safe, systematic erection; civil, structural and MEP execution.", ["Alignment, bolting, welding and grouting", "Daily progress monitoring"]),
    ("MEP Installation & Finishes", "C", "HVAC, electrical, plumbing and fire protection installation, testing and pre-commissioning.", ["Finishes and touch-ups, quality checks at all levels"]),
    ("Testing & Snag Closure", "C", "Functional testing of all systems, snag identification and rectification.", ["QA/QC inspections, client walkthrough and sign-off"]),
    ("Commissioning & O&M Training", "C", "System commissioning and training for operation and maintenance teams.", ["Submission of manuals and compliance documents"]),
    ("Handover", "C", "Final documentation, as-built drawings and dossiers, project handover and close-out.", []),
]
