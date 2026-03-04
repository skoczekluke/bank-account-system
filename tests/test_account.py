import pytest
from account import Account

def test_deposit_increases_balance() :
    acc = Account("Test User")
    acc.deposit(100)
    assert acc.get_balance() == 100

def test_withdraw_decreases_balance() :
    acc = Account("Test User")
    acc.deposit(100)
    acc.withdraw(40)
    assert acc.get_balance() == 60

def test_cannot_overdraw() :
    acc = Account("Test User")
    acc.deposit(50)

    with pytest.raises(ValueError) :
        acc.withdraw(100)

def test_negative_deposit() :
    acc = Account("Test User")

    with pytest.raises(ValueError):
        acc.deposit(-10)

def test_negative_withdrawal() :
    acc = Account("Test User")

    with pytest.raises(ValueError):
        acc.withdraw(-5)