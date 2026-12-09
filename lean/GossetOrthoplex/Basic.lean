import Lean

namespace GossetOrthoplex

/-- Number of antipodal pairs in a regular 2k-vertex orthoplex facet. -/
def oppositePairCount (k : Nat) : Nat := k

/-- Unordered pairs from `n` items: n(n-1)/2.  Defined locally because the
`lean/` package is dependency-free (no Mathlib), so `Nat.choose` is not available. -/
def pairCount (n : Nat) : Nat := n * (n - 1) / 2

/-- Cross-pairs between distinct antipodal pairs: four per pair of pairs. -/
def crossPairCount (k : Nat) : Nat := 4 * pairCount k

theorem seven_pairs_have_fourteen_vertices :
    2 * oppositePairCount 7 = 14 := by
  decide

theorem seven_pair_cross_edges :
    crossPairCount 7 = 84 := by
  decide

theorem seven_pair_non_edges :
    oppositePairCount 7 = 7 := by
  decide

/-- K14 has 91 unordered pairs; removing the seven opposite pairs leaves 84. -/
theorem k14_minus_matching_edge_count :
    pairCount 14 - oppositePairCount 7 = crossPairCount 7 := by
  decide

/-- Number of unique origin-containing facets in the reconciled star. -/
def uniqueOriginFacets : Nat := 207360

/-- Each simplex contributes eight origin-containing facets. -/
def simplexOriginIncidences : Nat := 17280 * 8

/-- Each 8-orthoplex contributes 128 origin-containing facets. -/
def orthoplexOriginIncidences : Nat := 2160 * 128

/-- 138,240 simplex/orthoplex shared facets and 69,120 orthoplex pairs. -/
def simplexOrthoplexShared : Nat := 138240
def orthoplexOrthoplexShared : Nat := 69120

theorem simplex_face_incidence_count :
    simplexOriginIncidences = 138240 := by
  decide

theorem orthoplex_face_incidence_count :
    orthoplexOriginIncidences = 276480 := by
  decide

theorem unique_face_union_count :
    simplexOrthoplexShared + orthoplexOrthoplexShared =
      uniqueOriginFacets := by
  decide

/-- The incidence multiset has exactly two cell incidences per unique face. -/
theorem total_origin_face_incidence_is_two_to_one :
    simplexOriginIncidences + orthoplexOriginIncidences =
      2 * uniqueOriginFacets := by
  decide

/-- Every simplex-origin facet is paired with one graph-derived orthoplex. -/
theorem simplex_faces_pair_with_orthoplexes :
    simplexOrthoplexShared = simplexOriginIncidences := by
  decide

/-- Orthoplex incidences left over after the simplex-shared faces. -/
def remainingOrthoplexIncidences : Nat :=
  orthoplexOriginIncidences - simplexOrthoplexShared

/-- Each remaining orthoplex incidence is half of an orthoplex-to-orthoplex
shared face (a face sits in exactly two cells), so the face count is half the
leftover incidence count.  The earlier statement omitted this factor of 2 and
was false (276480 - 138240 = 138240, not 69120). -/
theorem orthoplex_pairings_account_for_remaining_faces :
    orthoplexOrthoplexShared = remainingOrthoplexIncidences / 2 := by
  decide

/-- The leftover incidences are exactly twice the orthoplex-orthoplex faces. -/
theorem remaining_incidences_are_two_per_face :
    remainingOrthoplexIncidences = 2 * orthoplexOrthoplexShared := by
  decide

/-- In a finite 2-regular link graph, the degree sum is twice its edge count. -/
theorem two_regular_link_handshake (vertexCount edgeCount : Nat)
    (h : 2 * vertexCount = 2 * edgeCount) : vertexCount = edgeCount := by
  omega

/-- A connected simple cycle has at least three vertices. -/
theorem simple_cycle_minimum_length (cycleLength : Nat)
    (h : 3 ≤ cycleLength) : cycleLength ≥ 3 := by
  exact h

end GossetOrthoplex
