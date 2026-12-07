"""Thin sparse MILP builder on top of the HiGHS solver.

Building large models through a modelling layer one term at a time is slow
in Python. Here columns and rows are assembled as sparse arrays and passed
to HiGHS in one call.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional

import highspy
import numpy as np
from scipy import sparse

INF = highspy.kHighsInf


@dataclass
class SparseMILP:
    n_cols: int = 0
    cost: List[np.ndarray] = field(default_factory=list)
    lb: List[np.ndarray] = field(default_factory=list)
    ub: List[np.ndarray] = field(default_factory=list)
    integer: List[np.ndarray] = field(default_factory=list)
    rows: List[np.ndarray] = field(default_factory=list)
    cols: List[np.ndarray] = field(default_factory=list)
    vals: List[np.ndarray] = field(default_factory=list)
    row_lb: List[np.ndarray] = field(default_factory=list)
    row_ub: List[np.ndarray] = field(default_factory=list)
    n_rows: int = 0

    def add_cols(self, n: int, cost, lb=0.0, ub=INF, integer: bool = False) -> np.ndarray:
        idx = np.arange(self.n_cols, self.n_cols + n)
        self.cost.append(np.broadcast_to(np.asarray(cost, float), (n,)).copy())
        self.lb.append(np.broadcast_to(np.asarray(lb, float), (n,)).copy())
        self.ub.append(np.broadcast_to(np.asarray(ub, float), (n,)).copy())
        self.integer.append(np.full(n, integer))
        self.n_cols += n
        return idx

    def add_rows(self, n: int, lb, ub) -> np.ndarray:
        idx = np.arange(self.n_rows, self.n_rows + n)
        self.row_lb.append(np.broadcast_to(np.asarray(lb, float), (n,)).copy())
        self.row_ub.append(np.broadcast_to(np.asarray(ub, float), (n,)).copy())
        self.n_rows += n
        return idx

    def add_terms(self, rows, cols, vals) -> None:
        rows = np.asarray(rows, dtype=np.int64).ravel()
        cols = np.asarray(cols, dtype=np.int64).ravel()
        vals = np.broadcast_to(np.asarray(vals, float), rows.shape).ravel()
        keep = vals != 0
        self.rows.append(rows[keep])
        self.cols.append(cols[keep])
        self.vals.append(vals[keep])

    def solve(self, maximize: bool = True, time_limit: float = 300.0, mip_gap: float = 0.005,
              verbose: bool = False, start: Optional[np.ndarray] = None) -> "Solution":
        cost = np.concatenate(self.cost)
        A = sparse.coo_matrix((np.concatenate(self.vals), (np.concatenate(self.rows), np.concatenate(self.cols))),
                              shape=(self.n_rows, self.n_cols)).tocsc()
        A.sum_duplicates()
        lp = highspy.HighsLp()
        lp.num_col_ = self.n_cols
        lp.num_row_ = self.n_rows
        lp.col_cost_ = cost
        lp.col_lower_ = np.concatenate(self.lb)
        lp.col_upper_ = np.concatenate(self.ub)
        lp.row_lower_ = np.concatenate(self.row_lb) if self.row_lb else np.array([])
        lp.row_upper_ = np.concatenate(self.row_ub) if self.row_ub else np.array([])
        lp.a_matrix_.format_ = highspy.MatrixFormat.kColwise
        lp.a_matrix_.start_ = A.indptr
        lp.a_matrix_.index_ = A.indices
        lp.a_matrix_.value_ = A.data
        integ = np.concatenate(self.integer)
        if integ.any():
            lp.integrality_ = [highspy.HighsVarType.kInteger if b else highspy.HighsVarType.kContinuous
                               for b in integ]
        lp.sense_ = highspy.ObjSense.kMaximize if maximize else highspy.ObjSense.kMinimize
        h = highspy.Highs()
        h.setOptionValue("output_flag", bool(verbose))
        h.setOptionValue("time_limit", float(time_limit))
        h.setOptionValue("mip_rel_gap", float(mip_gap))
        h.passModel(lp)
        if start is not None and len(start) == self.n_cols and not np.isnan(start).any():
            sol0 = highspy.HighsSolution()
            sol0.col_value = list(np.asarray(start, float))
            sol0.value_valid = True
            h.setSolution(sol0)
        h.run()
        status = h.modelStatusToString(h.getModelStatus())
        sol = h.getSolution()
        x = np.array(sol.col_value) if sol.value_valid else np.full(self.n_cols, np.nan)
        info = h.getInfo()
        return Solution(status=status, x=x, objective=info.objective_function_value,
                        mip_gap=getattr(info, "mip_gap", np.nan))


@dataclass
class Solution:
    status: str
    x: np.ndarray
    objective: float
    mip_gap: float

    @property
    def ok(self) -> bool:
        return self.status in ("Optimal", "Time limit reached") and not np.isnan(self.x).any()
