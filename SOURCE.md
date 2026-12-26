# Proveniência e status — windows-ai-quantum-agents

- Origem: `https://github.com/alexandrepedrosaai/Windows-AGI-Mesh`
- Caminho: `WINDOWS-AI-QUANTUM-AGENT/AGENTS`
- Commit imutável do snapshot: `6f2aef13e5d1c9a573dbf62b6fb4cacfe61e659a`
- Função deste consumidor: Sandbox de auditoria para três protótipos Q# (orquestração, Bonsai e sensores); o CI detecta/documenta bloqueios estáticos e não afirma que os circuitos compilam ou controlam sensores reais.
- Uso: Verificação estática de integridade dos protótipos e dos identificadores ainda sem declaração.
- Estado do grafo: snapshot copiado; dependência upstream por reusable workflow **pendente**. Não há aresta afirmada nem alvo `uses:` quebrado.
- Workflow exclusivo planejado na origem: `.github/workflows/agi-mesh-windows-ai-quantum-agents.yml` — ainda precisa ser criado/revisado/testado na origem antes de qualquer referência.

Bloqueio conhecido: no arquivo de orquestração, `sec` e `op` são usados em denominadores sem declarações visíveis. O teste registra a condição para revisão; não certifica compilação Q#.
