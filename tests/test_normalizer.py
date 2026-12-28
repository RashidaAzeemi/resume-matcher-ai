
import pytest

from src.matcher.taxonomy.normalizer import extract_skills


def test_python_match():
    result = extract_skills("I know Python")
    assert "python" in result["canonical_skills"]


def test_python_alias():
    result = extract_skills("I use Python3 and py")
    assert "python" in result["canonical_skills"]


def test_sklearn_alias():
    result = extract_skills("I know sklearn")
    assert "scikit-learn" in result["canonical_skills"]


def test_nodejs_alias():
    result = extract_skills("NodeJS developer")
    assert "nodejs" in result["canonical_skills"]


def test_cpp_match():
    result = extract_skills("I know C++")
    assert "cpp" in result["canonical_skills"]


def test_csharp_match():
    result = extract_skills("I know C#")
    assert "csharp" in result["canonical_skills"]


def test_duplicates_removed():
    result = extract_skills("Python Python Python3")
    assert result["canonical_skills"].count("python") == 1


def test_empty_text():
    result = extract_skills("")
    assert result == {
        "canonical_skills": [],
        "raw_matched_aliases": []
    }


def test_whitespace_text():
    result = extract_skills("   ")
    assert result["canonical_skills"] == []


def test_google_does_not_match_go():
    result = extract_skills("I use Google Sheets")
    assert "go" not in result["canonical_skills"]


def test_react_does_not_match_r():
    result = extract_skills("I develop React applications")
    assert "r" not in result["canonical_skills"]


def test_case_insensitive():
    result = extract_skills("PYTHON and JAVASCRIPT")
    assert "python" in result["canonical_skills"]
    assert "javascript" in result["canonical_skills"]


def test_multiple_skills():
    result = extract_skills("Python, React, Docker and SQL")
    assert all(
        skill in result["canonical_skills"]
        for skill in ["python", "react", "docker", "sql"]
    )


def test_canonical_skills_sorted():
    result = extract_skills("Python, Docker, React")
    assert result["canonical_skills"] == sorted(
        result["canonical_skills"]
    )


def test_raw_aliases_returned():
    result = extract_skills("Python3 and sklearn")
    assert "Python3" in result["raw_matched_aliases"]
    assert "sklearn" in result["raw_matched_aliases"]


def test_google_does_not_match_go_inside_word():
    result = extract_skills("GoogleCloud")
    assert "go" not in result["canonical_skills"]


def test_vue_alias():
    result = extract_skills("I work with Vue 3")
    assert "vue" in result["canonical_skills"]


def test_dotnet_alias():
    result = extract_skills("I develop with .NET")
    assert "dotnet" in result["canonical_skills"]
