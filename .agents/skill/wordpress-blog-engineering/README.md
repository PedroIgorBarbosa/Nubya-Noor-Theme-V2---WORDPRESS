# WordPress Blog Engineering

Instale a pasta inteira no diretório de skills reconhecido pelo agente (por exemplo `.agents/skills/` no repositório, se suportado). A skill não é plugin/tema instalável no painel. Leia SKILL.md e módulos conforme a tarefa. Sem acesso ao WordPress real, não execute mudanças remotas nem afirme testes de integração.

Python 3.9+ para scripts; nenhuma dependência externa nos testes unitários. `php -l examples/recipes.php` verifica sintaxe, não execução das APIs WP. WP-CLI, Composer, PHPUnit, browser, Lighthouse e WordPress são ferramentas do projeto alvo e devem ser configuradas com versões compatíveis. Não incluídas no pacote.

```sh
python -m unittest discover -s tests -v
python scripts/wp_policy.py cases examples/decision-cases.json
python scripts/wp_audit.py theme examples/theme-fixture --wp-version 6.6
python scripts/wp_audit.py html examples/good.html --status 200 --canonical https://example.test/guide/ --indexable --lcp-id hero
python scripts/wp_audit.py budget examples/measurement-good.json
```
`wp_policy.py decide` exit 0 USE; 1 decisão não-USE (não erro de execução); `cases` 0 todos esperados; 1 divergência. `wp_audit.py` 0 PASS, 1 FAIL/REVIEW, 2 entrada inválida. `release assets/release-report.json` deve bloquear enquanto vazio. As evidências precisam ser verificadas pelo responsável; nenhum script concede autorização de deploy. Os exemplos bons e ruins são fixtures para provar o comportamento do kit, não testes de um site.

Formato de budget: `profile`, `environment`, `source`, `runs` (>=3), `aggregation: median`, `metrics` com valores numéricos não negativos ou null. Use bytes decimais efetivamente transferidos, tempos em ms; `lcp_image_bytes: 0` somente se o LCP não for imagem. Guarde evidência da captura e configuração. Para perfis adicionais copie policies/budgets.json, altere profile/limites com justificativa e execute --limits. O auditor não interpreta HAR/Lighthouse automaticamente nem certifica CWV. `source` e `environment` são declarações; não simule resultados em produção.

HTML: informe canonical esperado, status real e indexabilidade por rota, --lcp-id quando houver ID de imagem identificada, --affiliate-host apenas para hosts exclusivamente afiliados no contexto (ou data-affiliate=true). Verifique headers, links reais e structured data em testes de integração; triagem não acessa rede. HTML local não prova status HTTP real. Theme audit checa estrutura mínima de tema de blocos e compatibilidade básica; não serve como validador integral da versão WordPress. `examples/theme-fixture` não é um tema de produção.

## Organização no repositório

Os catálogos e casos JSON extensos foram separados por família; os arquivos de entrada originais são índices lidos transparentemente pelo motor Python.
