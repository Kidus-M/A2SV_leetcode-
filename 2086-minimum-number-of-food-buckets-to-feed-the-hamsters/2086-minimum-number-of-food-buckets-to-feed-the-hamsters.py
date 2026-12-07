import numpy as np
from scipy.sparse import coo_matrix
from scipy.optimize import milp, LinearConstraint, Bounds

class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        arr = np.frombuffer(hamsters.encode("ascii"), dtype=np.uint8)
        n = arr.size

        H = np.flatnonzero(arr == 72)
        E = np.flatnonzero(arr == 46)

        m = H.size
        k = E.size
        if m == 0:
            return 0
        if k == 0:
            return -1

        row_lookup = np.full(n, -1, dtype=np.int32)
        row_lookup[H] = np.arange(m, dtype=np.int32)

        left_targets = E - 1
        valid_left = left_targets >= 0
        r_left = row_lookup[left_targets[valid_left]]
        mask_l = r_left >= 0

        right_targets = E + 1
        valid_right = right_targets < n
        r_right = row_lookup[right_targets[valid_right]]
        mask_r = r_right >= 0

        rows = np.concatenate([r_left[mask_l], r_right[mask_r]])
        cols = np.concatenate([
            np.flatnonzero(valid_left)[mask_l],
            np.flatnonzero(valid_right)[mask_r],
        ])
        data = np.ones(rows.size, dtype=np.float64)

        A = coo_matrix((data, (rows, cols)), shape=(m, k)).tocsr()

        row_degrees = np.asarray(A.sum(axis=1)).ravel()
        if np.any(row_degrees == 0):
            return -1

        c = np.ones(k, dtype=np.float64)
        constraints = LinearConstraint(A, lb=np.ones(m), ub=np.full(m, np.inf))
        bounds = Bounds(lb=np.zeros(k), ub=np.ones(k))

        res = milp(c=c, integrality=np.zeros(k), bounds=bounds, constraints=constraints)
        return int(np.rint(res.fun)) if res.success else -1        