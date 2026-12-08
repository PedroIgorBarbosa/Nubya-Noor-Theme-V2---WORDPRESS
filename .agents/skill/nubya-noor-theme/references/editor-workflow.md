# Operação sem editar código

O motivo do novo tema é permitir que a administração altere layout e conteúdo sem tocar em PHP/CSS toda vez. O requisito é uso efetivo do Site Editor, não apenas ter theme.json no repositório.

## Onde editar (WordPress com tema de blocos)
- Aparência > Editor > Estilos: cores permitidas, tipografia, espaçamento e estilos de blocos.
- Aparência > Editor > Templates/Modelos: página inicial, artigo, arquivo, busca, 404. Nomes variam por versão/idioma.
- Editor > Padrões/Partes de template: cabeçalho e rodapé compartilhados, seções reutilizáveis. Alteração de padrão sincronizado afeta todas suas instâncias; padrão não sincronizado afeta apenas cópias novas.
- Posts > Add/Edit: conteúdo, imagens, categorias, tags, título, slug e campos do plugin SEO. Não mexer no template para editar um único artigo.
- Configurações > Leitura: escolha da página inicial estática e índice de posts, se usado. Verificar relação front-page/home.
- Menus/bloco Navigation: usar links de termos/páginas reais, sem `?s=` como categoria; busca separada.

## Regras de governança
Banco pode sobrescrever arquivos (`wp_template`, `wp_template_part`, `wp_global_styles`). Sempre diagnosticar tema ativo + override antes de concluir que novo arquivo falhou. Em staging autorizado, editar uma cópia, exportar via recursos do Site Editor quando disponíveis, revisar markup, incorporar ao Git e revalidar. Não apagar overrides nem resetar estilos automaticamente. Documentar cada ajuste que deve sobreviver ao deploy. Block locking seletivo só para impedir quebra de estrutura indispensável, não transformar tema em sistema impossível de editar. Permissões seguem papéis do WP.

## Teste de aceitação (manual/E2E)
Operador sem editar arquivo consegue: mudar texto/ordem de navegação, trocar destaque/consulta, editar rodapé, inserir padrão de comparação em artigo, alterar estilo autorizado, salvar e ver mudanças no front, exportar template e recuperar versão anterior em staging. Nenhum bloco inválido, nenhuma perda de conteúdo, sem alteração de URL. Se não conseguir, corrigir arquitetura ou documentar motivo e alternativa de UX antes da entrega.
