import pytest
from discount import caclulate_price


def test_regular_user_no_promo():
    assert caclulate_price(1000) == 1000.0


def test_vip_user():
    assert caclulate_price(1000, is_vip=True) == 850.0


def test_promo_sale10():
    assert caclulate_price(1000, promo_code="SALE10") == 900.0