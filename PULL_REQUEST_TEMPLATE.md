Add third-party imports and MLF-IA structure

This pull request adds:

- third_party/ minimal imports for projects with permissive licenses:
  - third_party/brunooomelo-lottery/  (brunooomelo/lottery)  — MIT
  - third_party/tigoCaval-Lottery-Br/ (tigoCaval/Lottery-Br) — MIT
  - third_party/gugapinheiro-lotofacil/ (gugapinheiro/lotofacil) — MIT

- Documentação/THIRD_PARTY.md — attributions and links for referenced projects.
- MLF-IA/ structure with placeholders (.gitkeep) for:
  - Gerador de Jogos
  - Conferência Automática
  - Estatísticas
  - Auditoria
  - ROI
  - Histórico
  - Operação Independência
  - Inteligência Artificial
  - Dashboard

Notes:
- Two referenced repositories were not copied due to unclear licensing (tomasbp2/lotterybr, LucasMoraesMarques/AppLoteria) and are listed in THIRD_PARTY.md as "referenciados — não copiados".
- Changes were made on branch `third_party-imports`.

Please review file additions and license attributions before merging.
