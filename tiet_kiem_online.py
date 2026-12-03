"""Tính số dư tiết kiệm online tự tái tục trên ví MoMo."""


def balance_after(principal, rate, years):
    # Mỗi năm tính lãi trên số dư đầu năm và làm tròn xuống ngay trong năm đó.
    if years == 0:
        return principal
    next_balance = principal + principal * rate // 100
    return balance_after(next_balance, rate, years - 1)


def history(principal, rate, years):
    # Lịch sử gồm số dư năm 0 và số dư cuối mỗi năm.
    if years == 0:
        return [principal]
    balances = history(principal, rate, years - 1)
    previous_balance = balances[-1]
    balances.append(previous_balance + previous_balance * rate // 100)
    return balances


if __name__ == "__main__":
    print("Gửi 10.000.000đ, lãi 6%/năm, sau 1 năm:", balance_after(10000000, 6, 1))
    print("Gửi 10.000.000đ, lãi 6%/năm, sau 3 năm:", balance_after(10000000, 6, 3))
    print("Lịch sử 3 năm:", history(10000000, 6, 3))
    print("Rút ngay trong năm đầu (0 năm):", balance_after(10000000, 6, 0))
