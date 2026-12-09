# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        l, r = 0, n
        while l <= r:
            m = (l + r) // 2

            # take a guess at midpoint
            guess_ret = guess(m)

            if guess_ret == 0:
                return m

            elif guess_ret == -1:
                # guess was too high
                r = m - 1

            else:
                # guess was too low
                l = m + 1

        return -1 