# Nubya Noor Theme — skill de projeto

Instale esta pasta ao lado de `anti-slop-design` e `wordpress-blog-engineering`. O auditor usa as duas por caminho relativo, sem alterar seus arquivos. Se o agente usar outro diretório de skills, mantenha as três juntas ou adapte caminhos conscientemente. Esta skill é especificação, governança, exemplos de contrato e validação; não é o tema WordPress, não instalar ZIP no painel.

Leia SKILL.md. Use `assets/theme-json-base.json` como referência de tokens, confirme WP alvo, valide fontes e requisitos. O pacote não inclui fontes nem tema implantável; `examples/theme-profile-fixture` é só fixture estática. As skills não concedem acesso ao servidor.

```sh
python -m unittest discover -s tests -v
python scripts/nubya_audit.py theme examples/theme-profile-fixture --wp-version 6.6
python scripts/nubya_audit.py release assets/nubya-release-report.json --wp-report ../wordpress-blog-engineering/assets/release-report.json --design-report ../anti-slop-design/assets/audit-report.json
```
Último comando deve falhar enquanto relatórios pendentes. `theme` checa estrutura e tokens, não schema completo/render/editor. `release` integra os dois checklists e rubrica, mas não verifica autenticidade de evidências e nunca autoriza produção. Códigos: 0 PASS, 1 FAIL/REVIEW, 2 entrada/dependência inválida. Testes desta skill usam relatórios sintéticos marcados no código; não representam auditoria de site.

Orçamentos de performance são propostas, sujeitos a medição e perfis. Use `../wordpress-blog-engineering/scripts/wp_audit.py budget CAPTURA.json --limits policies/budget-mobile-ads-off.json` (ajustar profile); desktop idem. Fontes candidatas pendentes de aprovação final. `references/editor-workflow.md` orienta uso do painel e versionamento. `references/implementation-plan.md` orienta execução por fatias, não substituir código por planejamento.
