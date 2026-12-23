
import unittest

from analyzer import (
    extract_skills,
    analyze_resume,
    calculate_similarity
)


class TestResumeAnalyzer(unittest.TestCase):

    def test_skill_matching(self):

        resume = "Python, SQL, Git"

        job = "Python, SQL, Git, Docker"

        result = analyze_resume(resume, job)

        self.assertEqual(
            result["skill_score"], 75.0
        )

        self.assertEqual(
            result["missing_skills"], ["Docker"]
        )


    def test_skill_aliases(self):

        skills = extract_skills(
            "Natural Language Processing, sklearn"
        )

        self.assertIn("NLP", skills)

        self.assertIn("Scikit-learn", skills)


    def test_case_insensitive(self):

        skills = extract_skills("PYTHON, sql")

        self.assertIn("Python", skills)

        self.assertIn("SQL", skills)


    def test_false_match(self):

        skills = extract_skills("JavaScript")

        self.assertNotIn("Java", skills)


    def test_empty_input(self):

        result = analyze_resume("", "")

        self.assertIsNone(result["skill_score"])


    def test_identical_text(self):

        score = calculate_similarity(
            "Python SQL",
            "Python SQL"
        )

        self.assertAlmostEqual(score, 100.0)


if __name__ == "__main__":

    unittest.main()
