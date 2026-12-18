[English](CONTRIBUTING.md) · **Português (Brasil)**

# Como contribuir

Obrigado por ajudar a manter este calendário correto. Correções, datas
criadas por uma norma nova, mudanças publicadas por um órgão regulador e
sugestões de datas para incluir são bem-vindas por
[GitHub Issues](https://github.com/LucasFerrazSEO/calendario-comercial-datas-comemorativas/issues)
ou pull request.

## Critérios de inclusão

Uma data ou uma regra de promoção só entra na lista se tudo isto for
verdade:

1. A data tem **uso comercial no Brasil** (varejo, comércio eletrônico
   ou serviços planejam campanhas em torno dela).
2. A **regra que define a data pode ser verificada**: um dia fixo ou uma
   regra móvel (cálculo da Páscoa, enésimo dia da semana de um mês) que
   dá a mesma data para quem a aplicar.
3. Cada norma é **lida em fonte oficial**: planalto.gov.br, Diário
   Oficial da União, Câmara dos Deputados, Senado, gov.br ou site do
   CONAR.
4. Uma data **criada por norma federal** vem com o link para o texto
   oficial dessa norma.

Post de blog, artigo de escritório de advocacia, guia de agência e
material de curso não valem como fonte de regra.

## Como sugerir uma mudança

Abra uma issue ou um pull request com:

- a data ou a regra de promoção;
- a norma, o artigo e o link para o texto oficial, ou a regra que define
  a data;
- o que mudou e desde quando (data de publicação ou de vigência).

## Pull requests

1. Edite só o `data/calendario.json`. As tabelas dos READMEs, os CSVs e
   o arquivo `.ics` são gerados.
2. Escreva a regra de cada data no campo `calc`. O script calcula a data
   a partir dela e confere a `date` escrita para o ano.
3. Use um `id` novo em kebab-case para data ou regra nova. Ids
   existentes não mudam.
4. Escreva cada nota nos três idiomas (`pt`, `en`, `es`), sem o caractere
   `|`.
5. Rode `python scripts/build.py` e faça commit dos arquivos que ele
   mudar.

## Regras para as notas

- Diga o que a norma diz, com o artigo. Marque qualquer interpretação
  como leitura desta lista.
- Não prometa posição, vendas, citação por IA nem qualquer outro
  resultado.
- Sem link de afiliado, de agência ou de consultor.
- Esta lista não é consultoria jurídica; as notas não devem soar como se
  fossem.
