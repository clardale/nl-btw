from decimal import Decimal as D

import pytest

from nl_btw import btw, btw_uit_incl, excl, incl


def test_hoog_tarief():
    assert btw(1000) == D("210.00")
    assert incl(1000) == D("1210.00")


def test_laag_en_nul():
    assert btw(100, "laag") == D("9.00")
    assert btw(100, "nul") == D("0.00")


def test_excl_uit_incl():
    assert excl("1210") == D("1000.00")
    assert btw_uit_incl("1210") == D("210.00")


def test_afronding_half_omhoog():
    assert btw("0.50") == D("0.11")  # 0,105


def test_eigen_percentage_en_fout():
    assert btw(100, 6) == D("6.00")
    with pytest.raises(ValueError):
        btw(100, -1)
