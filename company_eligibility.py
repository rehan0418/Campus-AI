# =====================================
# Company Eligibility Requirements
# =====================================

COMPANIES = {

    "TCS": {
        "min_cgpa": 6.5,
        "max_backlogs": 0,
        "min_programming": 6,
        "min_communication": 6
    },

    "Infosys": {
        "min_cgpa": 6.0,
        "max_backlogs": 0,
        "min_programming": 5,
        "min_communication": 5
    },

    "Wipro": {
        "min_cgpa": 6.0,
        "max_backlogs": 0,
        "min_programming": 5,
        "min_communication": 5
    },

    "Accenture": {
        "min_cgpa": 6.5,
        "max_backlogs": 0,
        "min_programming": 6,
        "min_communication": 6
    },

    "Capgemini": {
        "min_cgpa": 6.0,
        "max_backlogs": 0,
        "min_programming": 5,
        "min_communication": 5
    },

    "Tech Mahindra": {
        "min_cgpa": 6.0,
        "max_backlogs": 0,
        "min_programming": 5,
        "min_communication": 5
    },

    "Cognizant": {
        "min_cgpa": 6.0,
        "max_backlogs": 0,
        "min_programming": 5,
        "min_communication": 5
    }
}


# =====================================
# Check Eligibility
# =====================================

def check_eligibility(student, company):

    requirements = COMPANIES[company]

    conditions = []

    conditions.append({
        "requirement": f"CGPA ≥ {requirements['min_cgpa']}",
        "status": student["cgpa"] >= requirements["min_cgpa"]
    })

    conditions.append({
        "requirement": f"Backlogs ≤ {requirements['max_backlogs']}",
        "status": student["backlogs"] <= requirements["max_backlogs"]
    })

    conditions.append({
        "requirement": (
            f"Programming Skill ≥ "
            f"{requirements['min_programming']}/10"
        ),
        "status": (
            student["programming_skill"]
            >= requirements["min_programming"]
        )
    })

    conditions.append({
        "requirement": (
            f"Communication Skill ≥ "
            f"{requirements['min_communication']}/10"
        ),
        "status": (
            student["communication_skill"]
            >= requirements["min_communication"]
        )
    })

    eligible = all(
        condition["status"]
        for condition in conditions
    )

    return eligible, conditions