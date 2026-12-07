import FormalConjectures.ErdosProblems.«833»
import ErdosLean.Erdos833

/-!
Checks that `ErdosLean.erdos_833` proves *exactly* the statement `Erdos833.erdos_833` of
google-deepmind/formal-conjectures (imported unmodified, pinned in `lake-manifest.json`).
-/

theorem erdos_833_official : type_of% @Erdos833.erdos_833 := ErdosLean.erdos_833

#print axioms erdos_833_official
