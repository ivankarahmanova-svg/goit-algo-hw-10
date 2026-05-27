from collections import defaultdict
import time


COINS = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount):
    result = {}

    for coin in COINS:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= coin * count

    return result


def find_min_coins(amount):
    dp = [float('inf')] * (amount + 1)
    coin_used = [0] * (amount + 1)

    dp[0] = 0

    for coin in COINS:
        for i in range(coin, amount + 1):
            if dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                coin_used[i] = coin

    result = defaultdict(int)

    while amount > 0:
        coin = coin_used[amount]
        result[coin] += 1
        amount -= coin

    return dict(result)


if __name__ == "__main__":

    amount = 113

    print("Greedy:")
    print(find_coins_greedy(amount))

    print("\nDynamic Programming:")
    print(find_min_coins(amount))

    test_amount = 10000

    start = time.time()
    find_coins_greedy(test_amount)
    greedy_time = time.time() - start

    start = time.time()
    find_min_coins(test_amount)
    dp_time = time.time() - start

    print(f"\nGreedy time: {greedy_time:.8f} sec")
    print(f"DP time: {dp_time:.8f} sec")