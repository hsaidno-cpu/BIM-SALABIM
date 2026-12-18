# SPDX-License-Identifier: Apache-2.0
class PlanningError(Exception):
    """Base error for deterministic planning failures."""


class PlanningIncompleteError(PlanningError):
    """Required planning data is missing or unresolved."""


class DependencyError(PlanningError):
    """The work graph contains invalid or cyclic dependencies."""


class StaleBaselineError(PlanningError):
    """A plan or proposal targets a stale project/model revision."""


class ExecutionDeniedError(PlanningError):
    """An execution request violates authority or safety preconditions."""
