import Audit
open Lean Meta Elab Command

run_cmd do
  let env ← getEnv
  for (n, c) in env.constants do
    if n.getPrefix == `Zhou && c.isTheorem && !n.isInternal then
      let ax ← collectAxioms n
      let typ ← liftTermElabM do pure (← ppExpr c.type).pretty
      let deps := c.type.getUsedConstants ++ ((c.value? true).map (·.getUsedConstants)).getD #[]
      let names := fun (xs : Array Name) => toJson (xs.toList.map Name.toString |>.eraseDups.mergeSort)
      IO.println (Json.mkObj [("name",toJson n.toString), ("type",toJson typ),
        ("axioms",names ax), ("direct",names deps)]).compress
  IO.FS.writeFile "modules.txt" ("\n".intercalate (env.allImportedModuleNames.map (·.toString)).toList)
