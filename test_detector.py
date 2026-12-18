import pytest
from detector import check_sub, check_delete, check_insert, check_combo, check_homoglyph, check_levenshtein
def test_check_sub():
    assert check_sub('requets', 'requests') == (None)
    assert check_sub('reqxests', 'requests') == ("substitution")
    assert check_sub('reqxxsts', 'requests') == ("substitution")

def test_check_insert():
    assert check_insert('requestss', 'requests') == ("insertion")
    assert check_insert('req', 'requests') == (None)
    assert check_insert('requesxyz', 'requests') == (None)

def test_check_delete():
    assert check_delete('reuests', 'requests') == ("deletion")
    assert check_delete('requsts', 'requests') == ("deletion")
    assert check_delete('requestsy', 'requests') == (None)

def test_check_homoglyph():
    assert check_homoglyph('gоogle', 'google') == ("homoglyph")
    assert check_homoglyph('google', 'google') == (None)
    assert check_homoglyph('gooxle', 'google') == (None)
    assert check_homoglyph('gоogle-app', 'google') == (None)

def test_check_combo():
    assert check_combo('requests.plugin', 'requests') == ("combosquatting")
    assert check_combo('requestss', 'requests') == (None)

def test_check_levenshtein():
    assert check_levenshtein('rondom', ['random']) == ("levenshtein_similarity")
    assert check_levenshtein('numpy', ['random']) == (None)