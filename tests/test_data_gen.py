from src.matcher.data_gen import generate_data


def test_reproducibility():
    first = generate_data(seed=42)
    second = generate_data(seed=42)

    assert first == second


def test_dataset_sizes():
    candidates, jobs, outcomes = generate_data(seed=42)

    assert len(candidates) == 300
    assert len(jobs) == 60
    assert len(outcomes) == 1200
