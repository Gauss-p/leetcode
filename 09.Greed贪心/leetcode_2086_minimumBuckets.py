class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        nh = 'H'+hamsters+'H'
        if 'HHH' in nh:
            return -1
        return hamsters.count('H')-hamsters.count('H.H')

if __name__ == "__main__":
    s = Solution()
    hamsters = "H..H"
    print(s.minimumBuckets(hamsters))
