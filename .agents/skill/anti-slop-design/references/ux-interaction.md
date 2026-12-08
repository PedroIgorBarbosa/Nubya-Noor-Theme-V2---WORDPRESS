# UX, arquitetura da informação e interação

## Heurísticas (Nielsen)
| Heurística | Faça | Não faça | Valide |
|---|---|---|---|
| Estado visível | Estado atual, feedback de envio e erro | Sucesso falso ou spinner infinito | Rede lenta e erro |
| Mundo real | Nomes que o público usa | Nomes de classes internas | Teste de compreensão |
| Controle | Voltar, cancelar, desfazer quando possível | Modal sem saída | Escape, foco, navegação |
| Consistência | Mesma ação, mesmo nome e comportamento | Ícone igual com funções distintas | Teste de variantes |
| Prevenção | Restrições claras antes do erro | Campo inválido aceito silenciosamente | Entradas inválidas/limites |
| Reconhecimento | Navegação, busca e rótulos explícitos | Exigir memorização de caminhos | Encontrar conteúdo |
| Eficiência | Caminho curto, atalhos úteis | Etapas e filtros sem valor | Completar tarefa |
| Minimalismo | Informação relevante e legível | Ornamento que compete com ação | Comparação sem decoração |
| Recuperação | Erro específico, próximos passos, preservar entrada segura | 'Algo deu errado' sem alternativa | Erro de rede/servidor |
| Ajuda | Instrução no ponto de dificuldade | Tutoriais longos para operação simples | Usuário novo |

## Arquitetura da informação
Mapear categorias, hierarquia, taxonomia e URLs reais. Navegação para explorar; busca para localizar; curadoria para descobrir. Não fazer links para busca fingirem ser páginas de categoria. Não inventar 'Trending' quando a fonte é apenas ordem editorial. Breadcrumb somente quando localização estrutural ajuda. Para catálogo, filtros com dados verdadeiros, seleção distinguível sem cor, contagem real, limpar e estado vazio. Para conteúdo, títulos e sumário com destinos reais. Evitar menu que esconde tarefas importantes no desktop ou cria rolagem horizontal não intencional no mobile.

## Comportamento
Use links para navegar, botões para agir; elementos nativos antes de padrões ARIA customizados. Cada controle tem nome acessível, alvo adequado, foco, feedback e estado. Testar estados normal, foco, hover onde existe, ativo, desabilitado, carregando, vazio, sucesso e erro conforme se aplicarem. Não representar estado só por cor. Modais: foco inicial, contenção quando modal, Escape quando adequado, retorno do foco. Tabs: APG ou elementos nativos apropriados. Acordeão simples: details/summary. Não esconder informação essencial. Carrosséis: considerar alternativa estática, controles, acesso ao conteúdo e movimento; não criar autoplay por padrão.

## Motion
Animação responde à ação, comunica mudança ou sustenta narrativa justificada. Não repetir fade-up por seção, hover de escala em cada card, scroll hijack ou parallax por hábito. Respeitar prefers-reduced-motion, fornecer alternativa sem movimento e testar entrada/interrupção. Estado instantâneo pode ser melhor. Efeitos de alto custo exigem medição. Animações complexas são permitidas quando valor e restrições são demonstrados.

## Conteúdo e integridade
Não criar especialistas, depoimentos, contagens, testes, avaliações ou popularidade fictícios em produção. Marcar fixtures. Mensagens de botão descrevem consequência. Formulários de produção só exibem sucesso após retorno real; preservar privacidade, consentimento e segurança. Não executar interações destrutivas em testes de produção; usar ambiente controlado. Consulte catálogo UX/MO para ponderar cada componente.
