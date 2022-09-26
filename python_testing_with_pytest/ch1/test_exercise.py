#!/usr/bin/env python3

alpha = [1,2,3]

def test_in_list():
    assert 1 in alpha

def test_larger_than():
    assert alpha[0] < alpha[2]

def test_some_letter():
    assert 'abc' in alpha

def test_branch():
    if type(alpha) == str:
        assert 'abc' in alpha
    else:
        assert True