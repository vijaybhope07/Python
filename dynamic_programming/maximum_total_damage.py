class Solution:
    def maximumTotalDamage(self, power: list[int]) -> int:
        power.sort()
        unique_powers = []
        total_damages = []
        i = 0
        n = len(power)
        while i < n:
            current = power[i]
            total = current
            while i + 1 < n and power[i + 1] == current:
                i += 1
                total += current
            unique_powers.append(current)
            total_damages.append(total)
            i += 1
        m = len(unique_powers)
        dp = [0] * (m + 1)
        for j in range(m - 1, -1, -1):
            skip = dp[j + 1]
            take = total_damages[j]
            next_index = j + 1
            while next_index < m and unique_powers[next_index] - unique_powers[j] <= 2:
                next_index += 1
            take += dp[next_index]
            dp[j] = max(skip, take)
        return dp[0]
