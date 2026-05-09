from ats_engine.ats import calculate_ats_score

def test_ats_score():
    skills = ["Python", "React"]

    score = calculate_ats_score(skills)

    assert score == 20