import random
import json
from pathlib import Path
from datetime import datetime, timedelta

SEED = 42

CITIES = ["Karachi", "Lahore", "Islamabad", "Peshawar"]
SKILLS = [
    "Python", "python ", "JavaScript", "Node.js",
    "NodeJS", "SQL", "React", "Machine Learning",
    "Excel", "Java", "AWS", "Docker"
]

TITLES = [
    "Python Developer", "Data Analyst",
    "Frontend Developer", "Backend Developer",
    "AI Engineer", "Software Engineer"
]


def generate_data(seed=SEED):
    rng = random.Random(seed)

    candidates = []
    jobs = []
    outcomes = []

    for i in range(300):
        skills = rng.sample(SKILLS, rng.randint(1, 6))
        candidates.append({
            "candidate_id": f"C{i+1:03}",
            "city": rng.choice(CITIES),
            "years_exp": rng.choices(
                [0, 1, 2, 3, 5, 8],
                weights=[25, 20, 20, 15, 12, 8]
            )[0],
            "raw_skills": skills,
            "resume_text": (
                f"Candidate with experience in "
                f"{', '.join(skills)}."
            )
        })

    for i in range(60):
        required = rng.sample(SKILLS, 3)
        preferred = rng.sample(
            [s for s in SKILLS if s not in required],
            2
        )

        jobs.append({
            "job_id": f"J{i+1:03}",
            "title": rng.choice(TITLES),
            "required_skills": required,
            "preferred_skills": preferred,
            "created_at": (
                datetime(2026, 6, 1)
                + timedelta(days=rng.randint(0, 179))
            ).isoformat()
        })

    start = datetime(2026, 6, 1)

    for _ in range(1200):
        candidate = rng.choice(candidates)
        job = rng.choice(jobs)

        outcomes.append({
            "candidate_id": candidate["candidate_id"],
            "job_id": job["job_id"],
            "applied_at": (
                start + timedelta(
                    days=rng.randint(0, 179),
                    seconds=rng.randint(0, 86399)
                )
            ).isoformat(),
            "shortlisted": rng.choice([0, 1])
        })

    return candidates, jobs, outcomes


def save_jsonl(data, filename):
    path = Path("data/synthetic")
    path.mkdir(parents=True, exist_ok=True)

    with (path / filename).open("w", encoding="utf-8") as f:
        for item in data:
            f.write(json.dumps(item, sort_keys=True) + "\n")


def main():
    candidates, jobs, outcomes = generate_data()

    save_jsonl(candidates, "candidates.jsonl")
    save_jsonl(jobs, "jobs.jsonl")
    save_jsonl(outcomes, "outcomes.jsonl")

    print("Generated 300 candidates")
    print("Generated 60 jobs")
    print("Generated 1200 application outcomes")


if __name__ == "__main__":
    main()
