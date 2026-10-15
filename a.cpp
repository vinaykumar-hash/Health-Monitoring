#include <vector>
#include <numeric>
#include <algorithm>

class Solution {
public:
    int maxValidSplits(std::vector<int>& nums) {
        int n = nums.size();
        if (n <= 2) {
            if (n == 2) {
                return (nums[0] == nums[1]) ? 1 : 0;
            }
            return 0;
        }

        int K = 18;
        std::vector<std::vector<int>> st(K, std::vector<int>(n));
        for (int i = 0; i < n; ++i) {
            st[0][i] = nums[i];
        }
        for (int k = 1; k < K; ++k) {
            for (int i = 0; i + (1 << k) <= n; ++i) {
                st[k][i] = std::gcd(st[k - 1][i], st[k - 1][i + (1 << (k - 1))]);
            }
        }

        auto query_gcd = [&](int L, int R) -> int {
            if (L > R) return 0;
            int len = R - L + 1;
            int k = std::__lg(len);
            return std::gcd(st[k][L], st[k][R - (1 << k) + 1]);
        };

        std::vector<int> P(n), S(n);
        P[0] = nums[0];
        for (int i = 1; i < n; ++i) {
            P[i] = std::gcd(P[i - 1], nums[i]);
        }
        S[n - 1] = nums[n - 1];
        for (int i = n - 2; i >= 0; --i) {
            S[i] = std::gcd(S[i + 1], nums[i]);
        }

        int max_score = 0;

        {
            int G = P[n - 1];
            int L = std::lower_bound(P.begin(), P.end(), G, std::greater<int>()) - P.begin();
            int R = std::upper_bound(S.begin(), S.end(), G) - S.begin() - 1;
            max_score = std::max(max_score, std::max(0, R - L));
        }

        for (int k = 0; k < n; ++k) {
            int pref_val = (k > 0) ? P[k - 1] : 0;
            int suff_val = (k < n - 1) ? S[k + 1] : 0;
            int G_k = std::gcd(pref_val, suff_val);

            int L_k = 0;
            if (k > 0 && pref_val == G_k) {
                L_k = std::lower_bound(P.begin(), P.begin() + k, G_k, std::greater<int>()) - P.begin();
            } else {
                int low = k + 1, high = n - 1, best = n - 1;
                while (low <= high) {
                    int mid = low + (high - low) / 2;
                    if (std::gcd(pref_val, query_gcd(k + 1, mid)) == G_k) {
                        best = mid;
                        high = mid - 1;
                    } else {
                        low = mid + 1;
                    }
                }
                L_k = best - 1;
            }

            int R_k = 0;
            if (k < n - 1 && suff_val == G_k) {
                int orig_r = std::upper_bound(S.begin() + k + 1, S.end(), G_k) - S.begin() - 1;
                R_k = orig_r - 1;
            } else {
                int low = 0, high = k - 1, best = 0;
                while (low <= high) {
                    int mid = low + (high - low) / 2;
                    if (std::gcd(query_gcd(mid, k - 1), suff_val) == G_k) {
                        best = mid;
                        low = mid + 1;
                    } else {
                        high = mid - 1;
                    }
                }
                R_k = best;
            }

            max_score = std::max(max_score, std::max(0, R_k - L_k));
        }

        return max_score;
    }
};
