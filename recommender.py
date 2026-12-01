from hype_filter import detect_hype


def analyze_reels(reels):

    text = " ".join(reels).lower()

    # -----------------------------
    # INTEREST DETECTION
    # -----------------------------

    signals = {

        "Software Engineering": {
            "strong": [
                "software engineer",
                "software engineering",
                "coding interview",
                "software development",
                "developer career"
            ],
            "related": [
                "java",
                "python",
                "coding",
                "programming",
                "developer",
                "debugging",
                "programmer",
                "dsa",
                "programming meme"
            ]
        },

        "Artificial Intelligence": {
            "strong": [
                "artificial intelligence",
                "machine learning",
                "generative ai",
                "deep learning",
                "neural network"
            ],
            "related": [
                "chatgpt",
                "ai assistant",
                "ai coding",
                "automation"
            ]
        },

        "Technology & Hardware": {
            "strong": [
                "laptop comparison",
                "computer hardware",
                "processor",
                "graphics card"
            ],
            "related": [
                "laptop",
                "smartphone",
                "gpu",
                "cpu",
                "hardware",
                "device",
                "technology",
                "gadgets"
            ]
        },

        "Cybersecurity": {
            "strong": [
                "cybersecurity",
                "cyber security",
                "ethical hacking",
                "network security"
            ],
            "related": [
                "hacking",
                "phishing",
                "security",
                "password",
                "privacy"
            ]
        },

        "Technology Career": {
            "strong": [
                "software engineer career",
                "developer career",
                "coding career",
                "technology career"
            ],
            "related": [
                "career",
                "job",
                "interview",
                "resume",
                "placement",
                "developer"
            ]
        }
    }

    scores = {}

    for interest, groups in signals.items():

        score_value = 0

        for keyword in groups["strong"]:
            if keyword in text:
                score_value += 3

        for keyword in groups["related"]:
            if keyword in text:
                score_value += 1

        scores[interest] = score_value

    # Broader context reasoning

    if (
        scores["Software Engineering"] >= 2
        and scores["Technology Career"] >= 1
    ):
        scores["Software Engineering"] += 3

    if (
        scores["Software Engineering"] >= 2
        and scores["Technology & Hardware"] >= 1
    ):
        scores["Software Engineering"] += 1

    interest = max(scores, key=scores.get)

    score = scores[interest]

    # -----------------------------
    # MULTIPLE RECOMMENDATION
    # CANDIDATES
    # -----------------------------

    candidates = {

        "Software Engineering": [

            {
                "recommendation":
                    "How Software Engineers Prepare for Coding Interviews",
                "category": "DSA",
                "difficulty": "Intermediate",
                "educational_value": 9
            },

            {
                "recommendation":
                    "How to Improve Problem Solving for Programming",
                "category": "DSA",
                "difficulty": "Beginner",
                "educational_value": 8
            },

            {
                "recommendation":
                    "10 AI Tools That Will Get You a Job Instantly",
                "category": "Career",
                "difficulty": "Beginner",
                "educational_value": 4
            }
        ],

        "Artificial Intelligence": [

            {
                "recommendation":
                    "How Generative AI Actually Works",
                "category": "AI",
                "difficulty": "Beginner",
                "educational_value": 9
            },

            {
                "recommendation":
                    "How Machine Learning Models Learn From Data",
                "category": "AI",
                "difficulty": "Intermediate",
                "educational_value": 9
            },

            {
                "recommendation":
                    "10 AI Tools That Will Get You a Job Instantly",
                "category": "Career",
                "difficulty": "Beginner",
                "educational_value": 4
            }
        ],

        "Technology & Hardware": [

            {
                "recommendation":
                    "How CPUs and GPUs Work Together",
                "category": "Hardware",
                "difficulty": "Intermediate",
                "educational_value": 9
            },

            {
                "recommendation":
                    "How Computer Processors Handle Programs",
                "category": "Hardware",
                "difficulty": "Beginner",
                "educational_value": 8
            },

            {
                "recommendation":
                    "The Secret Laptop Trick That Makes You 10x Faster",
                "category": "Hardware",
                "difficulty": "Beginner",
                "educational_value": 3
            }
        ],

        "Cybersecurity": [

            {
                "recommendation":
                    "How Phishing Attacks Work",
                "category": "Cybersecurity",
                "difficulty": "Beginner",
                "educational_value": 9
            },

            {
                "recommendation":
                    "How Password Security Protects Your Accounts",
                "category": "Cybersecurity",
                "difficulty": "Beginner",
                "educational_value": 8
            },

            {
                "recommendation":
                    "The Secret Hacking Trick Nobody Knows",
                "category": "Cybersecurity",
                "difficulty": "Intermediate",
                "educational_value": 3
            }
        ],

        "Technology Career": [

            {
                "recommendation":
                    "How to Build a Software Engineering Skill Roadmap",
                "category": "Career",
                "difficulty": "Beginner",
                "educational_value": 8
            },

            {
                "recommendation":
                    "Skills Every Software Developer Should Learn",
                "category": "Career",
                "difficulty": "Beginner",
                "educational_value": 8
            },

            {
                "recommendation":
                    "Guaranteed Job With These 5 AI Tools",
                "category": "Career",
                "difficulty": "Beginner",
                "educational_value": 3
            }
        ]
    }

    # -----------------------------
    # EVALUATE CANDIDATES
    # -----------------------------

    evaluated = []

    for candidate in candidates[interest]:

        hype_result = detect_hype(
            candidate["recommendation"]
        )

        hype_score = hype_result["hype_score"]

        if hype_result["is_hype"]:
            continue

        quality_score = (
            candidate["educational_value"]
            - hype_score
        )

        evaluated.append({
            "candidate": candidate,
            "hype_result": hype_result,
            "quality_score": quality_score
        })

    # -----------------------------
    # SELECT BEST SAFE CANDIDATE
    # -----------------------------

    selected = max(
        evaluated,
        key=lambda x: x["quality_score"]
    )

    result = selected["candidate"]
    hype_result = selected["hype_result"]

    # -----------------------------
    # CONFIDENCE
    # -----------------------------

    if score >= 7:
        confidence = "High"
    elif score >= 4:
        confidence = "Medium"
    else:
        confidence = "Low"

    # -----------------------------
    # EXPLANATION
    # -----------------------------

    why_messages = {

        "Software Engineering":
            "The system detected a combination of programming, software engineering, career and technical signals. Instead of focusing on one programming language, it inferred a broader Software Engineering interest.",

        "Artificial Intelligence":
            "The watched Reels contain multiple AI-related signals. The recommendation focuses on understanding AI technology rather than promoting unrealistic AI-tool or job claims.",

        "Technology & Hardware":
            "The watched Reels show interest in technology and hardware. The recommendation explains an underlying computing concept rather than simply promoting another product.",

        "Cybersecurity":
            "The watched content contains cybersecurity-related signals. The recommendation provides practical security knowledge.",

        "Technology Career":
            "The watched Reels show technology-career interest. The recommendation focuses on building technical skills rather than making unrealistic job promises."
    }

    # -----------------------------
    # FINAL RESULT
    # -----------------------------
    rejected_candidates = []

    for candidate in candidates[interest]:

        hype_check = detect_hype(
            candidate["recommendation"]
        )

        if hype_check["is_hype"]:
            rejected_candidates.append(
                candidate["recommendation"]
            )
    return {

        "interest": interest,

        "why": why_messages[interest],

        "recommendation":
            result["recommendation"],

        "category":
            result["category"],

        "difficulty":
            result["difficulty"],

        "confidence":
            confidence,

        "recommendation_reason":
            "Multiple candidate recommendations were evaluated using educational value and hype filtering. High-hype candidates were rejected before selecting the final recommendation.",
         "candidates_evaluated":
    len(candidates[interest]),

"rejected_candidates":
    rejected_candidates,

"selected_reason":
    "The final recommendation had strong educational value and passed the hype filter.",
        "educational_value":
            result["educational_value"],

        "hype_score":
            hype_result["hype_score"],

        "is_hype":
            hype_result["is_hype"],

        "detected_hype":
            hype_result["detected_phrases"],

        "final_score":
            max(
                0,
                min(
                    10,
                    result["educational_value"]
                    - hype_result["hype_score"]
                )
            )
    }