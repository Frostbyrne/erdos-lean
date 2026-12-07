import FormalConjectures.ErdosProblems.«603»
import ErdosLean.Erdos603

/-!
Checks that `ErdosLean.erdos_603` proves *exactly* the statement `Erdos603.erdos_603` of
google-deepmind/formal-conjectures (imported unmodified, pinned in `lake-manifest.json`).
-/

theorem erdos_603_official : type_of% @Erdos603.erdos_603 := ErdosLean.erdos_603

#print axioms erdos_603_official
