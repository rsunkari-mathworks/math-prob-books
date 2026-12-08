# *Category Theory Through Problems* (v4): errata found while writing the solutions

Found while writing `Category-Theory-Through-Problems-Hints-and-Solutions-v4.md`. Every problem the solutions agent wrote about was worked through. Only one statement in the book is wrong, and it is minor.

| Where | Problem | Suggested fix |
|---|---|---|
| Field prerequisite (`prep-fields`), part (b), last parenthesis | "in a principal ideal domain $(m)$ is maximal iff $m$ is irreducible" is false for $m=0$ when the ring is a field: $(0)$ is then maximal, but $0$ is not irreducible under the book's definition (irreducibles are nonzero nonunits). The book uses only $m\ne0$ (a minimal polynomial in $K[x]$), so nothing later depends on the edge case. | Write "in a principal ideal domain, for $m\ne0$, $(m)$ is maximal iff $m$ is irreducible". |

The solutions entry for this prerequisite proves the corrected statement and notes the edge case.
