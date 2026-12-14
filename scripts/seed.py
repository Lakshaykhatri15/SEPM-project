"""Seed the database with 12 realistic sample assignments for demos."""

import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.database import Base, SessionLocal, engine
from app.models import Assignment

SAMPLES = [
    ("Linear Algebra Problem Set 4", "Mathematics",
     "Solve exercises 3.1–3.8 on eigenvalues and eigenvectors.", -3, "Pending"),
    ("Essay: Causes of World War I", "History",
     "1500-word essay with at least 5 academic sources.", -1, "Pending"),
    ("Python OOP Lab Report", "Computer Science",
     "Document the inheritance and polymorphism lab exercises.", 0, "Pending"),
    ("Chemistry Midterm Revision", "Chemistry",
     "Review chapters 4–7 on organic chemistry reactions.", 1, "Pending"),
    ("Group Presentation Slides", "Business Studies",
     "Prepare 10 slides on market segmentation strategies.", 2, "Pending"),
    ("Physics Experiment Write-up", "Physics",
     "Analyse pendulum data and calculate g with uncertainty.", 3, "Pending"),
    ("Reading Response: 1984", "English Literature",
     "Two-page critical response focusing on surveillance themes.", 5, "Pending"),
    ("Database ER Diagram", "Computer Science",
     "Design normalised ER diagram for the library system project.", 7, "Pending"),
    ("Statistics Homework 6", "Mathematics",
     "Hypothesis testing problems from chapter 9.", 10, "Pending"),
    ("Art Portfolio Review", "Visual Arts",
     "Select and annotate 8 pieces for the semester portfolio.", 14, "Completed"),
    ("Spanish Oral Practice", "Modern Languages",
     "Prepare 3-minute presentation on daily routines.", -5, "Completed"),
    ("Biology Cell Division Quiz Prep", "Biology",
     "Review mitosis and meiosis diagrams and key terminology.", -7, "Completed"),
]


def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if db.query(Assignment).count() > 0:
            print(f"Database already has {db.query(Assignment).count()} assignments — skipping seed.")
            return
        today = date.today()
        for title, subject, desc, offset, status in SAMPLES:
            db.add(Assignment(
                title=title,
                subject=subject,
                description=desc,
                due_date=today + timedelta(days=offset),
                status=status,
            ))
        db.commit()
        print(f"Seeded {len(SAMPLES)} sample assignments.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
