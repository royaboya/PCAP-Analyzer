from pathlib import Path

from core.reader import validate_pcap_path


def test_validate_pcap_path() -> None:
    """Verify that a valid packet capture returns the expected Path."""
    path = "./example_pcaps/http_witp_jpegs.cap"

    result = validate_pcap_path(path)

    assert isinstance(result, Path)
    assert result == Path(path)

    print("[PASS] test_validate_pcap_path")

def test_validate_empty_path() -> None:
    """Verify that an empty path raises a ValueError."""
    try:
        validate_pcap_path("")
    except ValueError:
        print("[PASS] test_validate_empty_path")
    else:
        raise AssertionError("Expected ValueError for an empty path")



# python -m tests.test_reader
if __name__ == "__main__":
    test_validate_pcap_path()
    test_validate_empty_path()