[English](README.md) · **Português (Brasil)** · [Español](README.es.md)

# calendario-comercial-datas-comemorativas

[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Code: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/calendario-comercial-datas-comemorativas/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/calendario-comercial-datas-comemorativas/actions/workflows/validate.yml)

Um **calendário comercial brasileiro** curado, com a regra por trás de
cada data. Para cada data do varejo (Dia do Consumidor, Páscoa, Dia das
Mães, Dia dos Namorados em 12 de junho, Dia dos Pais, Dia das Crianças,
Black Friday, Natal e outras), traz a regra que define a data (fixa ou
móvel, e como calculá-la), a data de 2027 calculada por script e
conferida, se a data vem de norma federal ou de costume comercial, o que
a lei e a autorregulamentação exigem de uma promoção nessa data, notas
práticas para conteúdo e SEO e o link oficial.

Criado e mantido por [Lucas Ferraz](https://lucasferraz.com), especialista em SEO e Generative Engine Optimization no Brasil, com conteúdo sob CC BY 4.0 e código sob a licença MIT. Para citar, use **Cite this repository** no GitHub (`CITATION.cff`).

> **Isto não é consultoria jurídica.** É um resumo das normas, escrito
> para ajudar o trabalho de marketing a ficar dentro delas. Leia a
> própria norma antes de lançar uma promoção e, na dúvida, consulte um
> advogado ou o órgão que aplica a norma.

## Em resumo

| | |
|---|---|
| O que é | Calendário comercial brasileiro curado, com a regra de cada data e o que a lei e a autorregulamentação exigem das promoções |
| Para quem é | Profissionais de SEO, equipes de conteúdo, profissionais de marketing de e-commerce e varejo e agências que planejam campanhas para datas brasileiras |
| Problema que resolve | Saber, com meses de antecedência, quando cai cada data, se ela é fixa ou móvel e o que uma promoção, um sorteio ou um anúncio dirigido a crianças precisa respeitar |
| O que inclui | 15 datas com a data de 2027, dia da semana, regra e fonte oficial; 17 regras de promoção (Código de Defesa do Consumidor, decreto do comércio eletrônico, exibição de preços, promoções com prêmio, CONAR, publicidade para crianças) com artigo e link; notas em português, inglês e espanhol; CSV, JSON e um arquivo `.ics` para importar em um calendário |
| Idioma do conteúdo | Português brasileiro, com versões em inglês e espanhol |
| Superfícies relacionadas | Google Search, Google Ads, Perfil da Empresa no Google, Instagram, AI Overviews, AI Mode, ChatGPT, Gemini |
| Limitações | Normas mudam e tribunais as interpretam; o script calcula datas, mas não conhece feriados decretados depois. Não é consultoria jurídica. Veja [Limitações](#limitações) |
| Licença | Conteúdo CC BY 4.0, código MIT |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com), agência de SEO e GEO sediada em Belo Horizonte, que atende empresas em todo o Brasil e brasileiros com negócio em qualquer país |
| Como citar | `Cite this repository` (`CITATION.cff`), ids estáveis como `dia-das-maes` ou `black-friday` |

## Sumário

- [Em resumo](#em-resumo)
- [Datas](#datas)
- [Como ler a tabela](#como-ler-a-tabela)
- [Regras de promoção](#regras-de-promoção)
- [Por onde começar](#por-onde-começar)
- [Data a data](#data-a-data)
- [Avaliados e deixados de fora](#avaliados-e-deixados-de-fora)
- [Perguntas frequentes](#perguntas-frequentes)
- [Limitações](#limitações)
- [Método](#método)
- [Formatos de arquivo](#formatos-de-arquivo)
- [Repositórios relacionados](#repositórios-relacionados)
- [Como contribuir](#como-contribuir)
- [Autor](#autor)
- [Licença](#licença)

## Datas

<!-- BEGIN:dates -->
| Data | 2027 | Dia da semana | Tipo | Regra | Base | Feriado |
|---|---|---|---|---|---|---|
| [Ano-Novo](#ano-novo) | 2027-01-01 | sexta-feira | Fixa | Fixa, 1º de janeiro. | Norma federal | Feriado nacional |
| [Carnaval](#carnaval) | 2027-02-09 | terça-feira | Móvel | Móvel: a terça-feira de Carnaval cai 47 dias antes da Páscoa (segunda, 48 dias antes; Quarta-feira de Cinzas, 46 dias antes). | Calendário religioso | Ponto facultativo (federal) |
| [Dia Internacional da Mulher](#dia-internacional-da-mulher) | 2027-03-08 | segunda-feira | Fixa | Fixa, 8 de março. | Norma federal | Não |
| [Dia do Consumidor](#dia-do-consumidor) | 2027-03-15 | segunda-feira | Fixa | Fixa, 15 de março. | Norma federal | Não |
| [Páscoa](#páscoa) | 2027-03-28 | domingo | Móvel | Móvel: primeiro domingo depois da primeira lua cheia eclesiástica em ou após 21 de março (cálculo gregoriano). Cai entre 22 de março e 25 de abril. | Calendário religioso | Não |
| [Dia das Mães](#dia-das-mães) | 2027-05-09 | domingo | Móvel | Móvel: segundo domingo de maio. | Norma federal | Não |
| [Dia dos Namorados](#dia-dos-namorados) | 2027-06-12 | sábado | Fixa | Fixa, 12 de junho, véspera do dia de Santo Antônio. No Brasil não coincide com o 14 de fevereiro. | Convenção comercial | Não |
| [Festas juninas (São João)](#festas-juninas-são-joão) | 2027-06-24 | quinta-feira | Fixa | O dia de São João é fixo, 24 de junho; as festas ocupam o mês de junho e parte de julho. | Calendário religioso | Não |
| [Dia dos Avós](#dia-dos-avós) | 2027-07-26 | segunda-feira | Fixa | Fixa, 26 de julho, dia de São Joaquim e Sant'Ana no calendário católico. | Calendário religioso | Não |
| [Dia dos Pais](#dia-dos-pais) | 2027-08-08 | domingo | Móvel | Móvel: segundo domingo de agosto. Não coincide com o Father's Day dos Estados Unidos (terceiro domingo de junho). | Convenção comercial | Não |
| [Dia do Cliente](#dia-do-cliente) | 2027-09-15 | quarta-feira | Fixa | Fixa, 15 de setembro. | Convenção comercial | Não |
| [Dia das Crianças](#dia-das-crianças) | 2027-10-12 | terça-feira | Fixa | Fixa, 12 de outubro, mesmo dia do feriado de Nossa Senhora Aparecida. | Norma federal | Feriado nacional |
| [Black Friday](#black-friday) | 2027-11-26 | sexta-feira | Móvel | Móvel: sexta-feira seguinte ao Dia de Ação de Graças dos Estados Unidos (quarta quinta-feira de novembro). Cai entre 23 e 29 de novembro. | Convenção comercial | Não |
| [Cyber Monday](#cyber-monday) | 2027-11-29 | segunda-feira | Móvel | Móvel: segunda-feira seguinte à Black Friday. | Convenção comercial | Não |
| [Natal](#natal) | 2027-12-25 | sábado | Fixa | Fixa, 25 de dezembro. | Norma federal | Feriado nacional |
<!-- END:dates -->

## Como ler a tabela

- **Tipo.** Datas fixas caem no mesmo dia todo ano. Datas móveis seguem
  uma regra (cálculo da Páscoa ou o enésimo dia da semana de um mês).
- **Regra.** Como encontrar a data em qualquer ano. O script aplica a
  regra e falha se a data escrita nos dados for diferente da calculada.
- **Base.** *Norma federal* quando uma lei ou decreto cria a data;
  *convenção comercial* quando ela nasceu como campanha do varejo;
  *calendário religioso* quando acompanha uma festa religiosa. Uma data
  de convenção não tem regra legal própria; as regras de promoção abaixo
  continuam valendo.
- **Feriado.** Se o dia é feriado nacional por lei federal. *Ponto
  facultativo* vale só para o serviço público federal e depende de
  portaria anual.

Notas marcadas como **leitura desta lista** são uma interpretação do
texto, e não o que a norma diz com todas as letras.

## Regras de promoção

<!-- BEGIN:rules -->
| Id | Regra | Tipo | Fonte | O que exige |
|---|---|---|---|---|
| `oferta-vincula` | Oferta vincula | Lei | [CDC (Lei 8.078/1990), arts. 30 e 35](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) | Toda informação ou publicidade suficientemente precisa obriga o fornecedor e integra o contrato (art. 30). Se ele recusar cumprir a oferta, o consumidor escolhe entre exigir o cumprimento, aceitar produto equivalente ou desfazer o negócio com devolução do que pagou (art. 35). |
| `informacao-clara` | Informação clara na oferta | Lei | [CDC (Lei 8.078/1990), arts. 6º, III, e 31](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) | A oferta deve trazer informações corretas, claras, precisas, ostensivas e em língua portuguesa, com especificação de quantidade, características, qualidade e preço. |
| `publicidade-enganosa` | Publicidade enganosa, inclusive por omissão | Lei | [CDC (Lei 8.078/1990), art. 37, §1º e §3º](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) | É proibida a publicidade capaz de induzir o consumidor em erro sobre preço, quantidade ou qualquer outro dado, inclusive quando deixa de informar dado essencial. Um desconto calculado sobre preço que nunca foi praticado cai aqui (leitura desta lista). |
| `limite-e-preco` | Limite por cliente e alta de preço | Lei | [CDC (Lei 8.078/1990), art. 39, I e X](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) | É prática abusiva limitar a quantidade por cliente sem justa causa (inciso I) e elevar o preço sem justa causa (inciso X). Estoque reduzido e limite por cliente devem estar na própria oferta (leitura desta lista, com o art. 2º, VI, do Decreto 7.962/2013). |
| `oferta-online` | Condições integrais da oferta online | Lei | [Decreto 7.962/2013, art. 2º, IV a VI](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d7962.htm) | O site deve mostrar, em local de destaque, as despesas adicionais discriminadas no preço (como frete e seguro), as condições integrais da oferta (pagamento, disponibilidade, prazo de entrega) e informações claras sobre qualquer restrição à oferta. |
| `arrependimento` | Direito de arrependimento | Lei | [CDC (Lei 8.078/1990), art. 49](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) | Na compra feita fora do estabelecimento (internet, telefone), o consumidor pode desistir em 7 dias, contados da assinatura ou do recebimento, com devolução dos valores pagos, atualizados. Vale também para produto comprado em promoção. |
| `afixacao-de-preco` | Afixação de preço e descontos por pagamento | Lei | [Decreto 5.903/2006 e Lei 10.962/2004, Decreto 5.903, arts. 2º a 4º; Lei 10.962, arts. 5º e 5º-A](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/decreto/d5903.htm) | O preço deve ser correto, claro, legível e visível, com o total à vista discriminado. Se houver dois preços para o mesmo item, o consumidor paga o menor (Lei 10.962, art. 5º). Desconto por prazo ou meio de pagamento deve ficar em local e formato visíveis (art. 5º-A, incluído pela Lei 13.455/2017). Nenhuma das duas normas trata de preço anterior ou de/por. |
| `preco-anterior-conar` | Preço anterior comprovável (CONAR) | Autorregulação | [CBAP, CONAR, art. 27, §3º, e Anexo F, item 2](https://www.conar.org.br/codigos?section=codigo) | Quem anuncia redução de preço deve poder comprová-la com anúncio ou documento que mostre o preço anterior (art. 27, §3º). No varejo, o anúncio deve mostrar o preço antigo e o novo, salvo quando a redução vier em percentual (Anexo F, item 2). É autorregulação, aplicada pelo Conselho de Ética do CONAR, não lei. |
| `sorteio-autorizacao` | Sorteio, vale-brinde e concurso com compra precisam de autorização | Lei | [Lei 5.768/1971 e Secretaria de Prêmios e Apostas (Ministério da Fazenda), Lei 5.768, art. 1º; Portaria SEAE/ME 7.638/2022](https://www.gov.br/fazenda/pt-br/composicao/orgaos/secretaria-de-premios-e-apostas/promocao-comercial/promocao-comercial) | A distribuição gratuita de prêmios por sorteio, vale-brinde ou concurso, como propaganda, depende de autorização prévia do Ministério da Fazenda. Hoje quem autoriza é a Secretaria de Prêmios e Apostas (SPA), pelo sistema SCPC, com pedido feito de 40 a 120 dias antes do início da promoção, segundo a página oficial da SPA. Sorteio decidido na semana da data não cabe no prazo. |
| `concurso-cultural` | Concurso exclusivamente cultural dispensa autorização | Lei | [Lei 5.768/1971, art. 3º, II](https://www.planalto.gov.br/ccivil_03/leis/l5768.htm) | Independe de autorização o prêmio dado pelo resultado de concurso exclusivamente cultural ou artístico. Se a participação depender de compra ou se o concurso estiver vinculado a produto, ele deixa de ser cultural e volta a exigir autorização (leitura desta lista, conforme a regulamentação da SPA). |
| `sorteio-sem-autorizacao` | Promoção sem autorização tem multa | Lei | [Lei 5.768/1971, arts. 12 e 13 (redação da Lei 14.790/2023)](https://www.planalto.gov.br/ccivil_03/leis/l5768.htm) | As sanções podem ser aplicadas de forma alternativa ou cumulativa e incluem multa de até 100% da soma dos valores dos prêmios prometidos e advertência. |
| `crianca-cdc` | Publicidade que se aproveita da criança é abusiva | Lei | [CDC (Lei 8.078/1990), art. 37, §2º](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) | É abusiva, entre outras, a publicidade que se aproveita da deficiência de julgamento e experiência da criança. |
| `crianca-conanda` | Resolução 163 do Conanda | Lei | [Resolução Conanda 163/2014, art. 2º, I a IX](https://www.gov.br/mdh/pt-br/acesso-a-informacao/participacao-social/conselho-nacional-dos-direitos-da-crianca-e-do-adolescente-conanda/resolucoes/resolucao-163-_publicidade-infantil.pdf) | Considera abusivo dirigir publicidade e comunicação mercadológica à criança para persuadi-la a consumir, com recursos como linguagem infantil e excesso de cores, promoção com prêmios ou brindes colecionáveis com apelo infantil e promoção com competições ou jogos com apelo infantil. Inclui as promoções entre as ferramentas de comunicação mercadológica (art. 1º, §2º). A resolução se apoia no CDC e no ECA e não prevê sanção própria. |
| `crianca-conar` | Crianças e jovens no código do CONAR | Autorregulação | [CBAP, CONAR, art. 37](https://www.conar.org.br/codigos?section=codigo) | Nenhum anúncio dirige apelo imperativo de consumo diretamente à criança. O código pede que o anúncio não constranja os pais a comprar, não use crianças como porta-vozes de apelo direto, não imponha superioridade pelo consumo e respeite a menor capacidade de discernimento. Para o código, criança é quem tem até 12 anos incompletos. |
| `eca-digital` | ECA Digital: sem perfilamento de criança para anúncio | Lei | [Lei 15.211/2025, arts. 22 e 26](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15211.htm) | Em vigor desde 17 de março de 2026, veda o perfilamento para direcionar publicidade comercial a crianças e adolescentes (art. 22) e o uso de perfil comportamental para esse fim (art. 26). Campanha segmentada por interesse infantil em plataforma digital precisa respeitar esse limite (leitura desta lista). |
| `dados-do-cadastro` | Dados do cadastro da promoção | Lei | [LGPD (Lei 13.709/2018), arts. 6º, 7º, 9º e 14](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm) | A LGPD não tem artigo próprio para promoção. Valem as regras gerais: finalidade e necessidade (art. 6º), base legal (art. 7º), informação clara ao titular (art. 9º) e, para dados de criança, consentimento específico de pelo menos um dos pais ou responsável (art. 14). |
| `orientacao-senacon` | Orientação da Senacon sobre descontos | Orientação oficial | [Senacon, Ministério da Justiça e Segurança Pública, notícia Black Friday e descontos enganosos](https://www.gov.br/mj/pt-br/assuntos/noticias/black-friday-saiba-como-identificar-descontos-enganosos) | Não é norma. A Secretaria Nacional do Consumidor alerta para o aumento de preço antes do desconto (o dobro da metade), lembra que o prazo de entrega integra a oferta e que o arrependimento de 7 dias vale nas compras online. |
<!-- END:rules -->

## Por onde começar

1. Encontre a data na [tabela](#datas) e confirme o dia para o ano que
   você está planejando (`python scripts/build.py --year 2028` para
   outros anos).
2. Se a campanha tiver sorteio, vale-brinde ou concurso ligado a uma
   compra, conte de 40 a 120 dias para trás e protocole o pedido na SPA
   antes de qualquer outra coisa.
3. Escreva a página da oferta com as condições completas na própria
   página: preço, frete, pagamento, prazo de entrega, estoque e qualquer
   limite por cliente.
4. Se o anúncio falar em redução de preço, guarde prova datada do preço
   anterior.
5. Se crianças puderem ser o público (Páscoa, Dia das Crianças, Natal),
   escreva para o adulto que compra e confira as regras sobre crianças.
6. Anote a data em que você conferiu cada norma.

## Data a data

<!-- BEGIN:details -->
### Ano-Novo

**2027:** 2027-01-01 (sexta-feira). **Como calcular:** Fixa, 1º de janeiro.

**Fonte oficial:** [Lei 662/1949, art. 1º (redação da Lei 10.607/2002)](https://www.planalto.gov.br/ccivil_03/leis/l0662.htm)

**Regras de promoção que se aplicam:** [Oferta vincula](#regras-de-promoção), [Condições integrais da oferta online](#regras-de-promoção), [Sorteio, vale-brinde e concurso com compra precisam de autorização](#regras-de-promoção)

**Pontos de atenção da data**

- O Réveillon (31 de dezembro) não é feriado por lei; a véspera depende da portaria anual de pontos facultativos do governo federal, que vale só para o serviço público federal.

**Na prática, para conteúdo e SEO**

- Liquidação de janeiro herda as regras de preço da Black Friday e do Natal: se o anúncio fala em redução, guarde a prova do preço anterior.

Conferido em: 2026-12-18.

### Carnaval

**2027:** 2027-02-09 (terça-feira). **Como calcular:** Móvel: a terça-feira de Carnaval cai 47 dias antes da Páscoa (segunda, 48 dias antes; Quarta-feira de Cinzas, 46 dias antes).

**Fonte oficial:** nenhuma; não há norma federal que crie esta data

**Regras de promoção que se aplicam:** [Oferta vincula](#regras-de-promoção), [Publicidade enganosa, inclusive por omissão](#regras-de-promoção), [Condições integrais da oferta online](#regras-de-promoção)

**Pontos de atenção da data**

- Carnaval não está na Lei 662/1949 e não é feriado nacional. No serviço público federal costuma ser ponto facultativo, por portaria anual; a portaria de 2027 ainda não tinha saído na data da conferência. Muitos municípios e estados têm feriado próprio.

**Na prática, para conteúdo e SEO**

- Por ser móvel, o Carnaval muda de mês de um ano para outro (fevereiro ou março). Conteúdo sazonal com a data no título precisa ser revisado todo ano; o script deste repositório calcula a data de qualquer ano.

Conferido em: 2026-12-18.

### Dia Internacional da Mulher

**2027:** 2027-03-08 (segunda-feira). **Como calcular:** Fixa, 8 de março.

**Fonte oficial:** [Lei 6.791/1980, art. 1º (redação da Lei 15.261/2025)](https://www.planalto.gov.br/ccivil_03/leis/1980-1988/l6791.htm); [Lei 15.261/2025, art. 3º](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15261.htm)

**Regras de promoção que se aplicam:** [Publicidade enganosa, inclusive por omissão](#regras-de-promoção), [Sorteio, vale-brinde e concurso com compra precisam de autorização](#regras-de-promoção)

**Pontos de atenção da data**

- A Lei 15.261/2025 mudou a Lei 6.791/1980: o Dia Nacional da Mulher passou de 30 de abril para 8 de março, e o Dia Internacional da Mulher entrou no calendário nacional (art. 1º-A).
- Data de reivindicação de direitos antes de ser data de venda. Peça que trate a data só como ocasião de desconto tende a ser lida como fora do tom (leitura desta lista).

**Na prática, para conteúdo e SEO**

- Conteúdo informativo (história da data, dados públicos com fonte) tende a ser mais útil que página de oferta nesta data.

Conferido em: 2026-12-18.

### Dia do Consumidor

**2027:** 2027-03-15 (segunda-feira). **Como calcular:** Fixa, 15 de março.

**Fonte oficial:** [Lei 10.504/2002, art. 1º](https://www.planalto.gov.br/ccivil_03/leis/2002/l10504.htm)

**Regras de promoção que se aplicam:** [Oferta vincula](#regras-de-promoção), [Informação clara na oferta](#regras-de-promoção), [Publicidade enganosa, inclusive por omissão](#regras-de-promoção), [Limite por cliente e alta de preço](#regras-de-promoção), [Condições integrais da oferta online](#regras-de-promoção), [Direito de arrependimento](#regras-de-promoção), [Afixação de preço e descontos por pagamento](#regras-de-promoção), [Preço anterior comprovável (CONAR)](#regras-de-promoção)

**Pontos de atenção da data**

- A Lei 10.504/2002 institui o Dia Nacional do Consumidor e manda os órgãos de defesa do consumidor promoverem eventos. A lei não cria nenhuma regra de desconto; a promoção segue o CDC.
- A Semana do Consumidor é costume do varejo, sem norma federal que a crie.

**Na prática, para conteúdo e SEO**

- Página de oferta com URL sem ano (reaproveitada a cada edição) guarda os links e o histórico de um ano para o outro (leitura desta lista).

Conferido em: 2026-12-18.

### Páscoa

**2027:** 2027-03-28 (domingo). **Como calcular:** Móvel: primeiro domingo depois da primeira lua cheia eclesiástica em ou após 21 de março (cálculo gregoriano). Cai entre 22 de março e 25 de abril.

**Fonte oficial:** [Lei 9.093/1995, art. 2º (Sexta-Feira da Paixão)](https://www.planalto.gov.br/ccivil_03/leis/l9093.htm)

**Regras de promoção que se aplicam:** [Oferta vincula](#regras-de-promoção), [Informação clara na oferta](#regras-de-promoção), [Publicidade enganosa, inclusive por omissão](#regras-de-promoção), [Condições integrais da oferta online](#regras-de-promoção), [Sorteio, vale-brinde e concurso com compra precisam de autorização](#regras-de-promoção), [Publicidade que se aproveita da criança é abusiva](#regras-de-promoção), [Resolução 163 do Conanda](#regras-de-promoção), [Crianças e jovens no código do CONAR](#regras-de-promoção)

**Pontos de atenção da data**

- Domingo de Páscoa não é feriado nacional pela Lei 662/1949. A Sexta-Feira da Paixão (26 de março em 2027) é feriado religioso quando declarada em lei municipal, dentro do limite de quatro feriados religiosos por município (Lei 9.093/1995, art. 2º).
- Chocolate com brinquedo ou brinde colecionável voltado à criança entra no rol de práticas que a Resolução 163 do Conanda considera abusivas quando a comunicação se dirige à criança.

**Na prática, para conteúdo e SEO**

- Em 2027 a Páscoa cai em março, mais cedo que em 2026 (5 de abril). O planejamento de conteúdo precisa começar antes do que no ano anterior.

Conferido em: 2026-12-18.

### Dia das Mães

**2027:** 2027-05-09 (domingo). **Como calcular:** Móvel: segundo domingo de maio.

**Fonte oficial:** [Decreto 21.366/1932](https://www.planalto.gov.br/ccivil_03/decreto/1930-1949/d21366.htm)

**Regras de promoção que se aplicam:** [Oferta vincula](#regras-de-promoção), [Informação clara na oferta](#regras-de-promoção), [Publicidade enganosa, inclusive por omissão](#regras-de-promoção), [Limite por cliente e alta de preço](#regras-de-promoção), [Condições integrais da oferta online](#regras-de-promoção), [Direito de arrependimento](#regras-de-promoção), [Afixação de preço e descontos por pagamento](#regras-de-promoção), [Preço anterior comprovável (CONAR)](#regras-de-promoção), [Sorteio, vale-brinde e concurso com compra precisam de autorização](#regras-de-promoção), [Concurso exclusivamente cultural dispensa autorização](#regras-de-promoção), [Promoção sem autorização tem multa](#regras-de-promoção), [Dados do cadastro da promoção](#regras-de-promoção)

**Pontos de atenção da data**

- O Decreto 21.366/1932 consagra o segundo domingo de maio às mães. A página do Planalto não mostra revogação.
- Promessa de entrega até a data integra a oferta (CDC, art. 30). Prazo descumprido permite ao consumidor exigir o cumprimento ou desfazer a compra.

**Na prática, para conteúdo e SEO**

- Sorteio de Dia das Mães precisa de autorização pedida com antecedência na SPA; a decisão de fazer sorteio entra no planejamento junto com a pauta de conteúdo, não na semana da data.

Conferido em: 2026-12-18.

### Dia dos Namorados

**2027:** 2027-06-12 (sábado). **Como calcular:** Fixa, 12 de junho, véspera do dia de Santo Antônio. No Brasil não coincide com o 14 de fevereiro.

**Fonte oficial:** nenhuma; não há norma federal que crie esta data

**Regras de promoção que se aplicam:** [Oferta vincula](#regras-de-promoção), [Publicidade enganosa, inclusive por omissão](#regras-de-promoção), [Condições integrais da oferta online](#regras-de-promoção), [Direito de arrependimento](#regras-de-promoção), [Preço anterior comprovável (CONAR)](#regras-de-promoção), [Sorteio, vale-brinde e concurso com compra precisam de autorização](#regras-de-promoção), [Concurso exclusivamente cultural dispensa autorização](#regras-de-promoção)

**Pontos de atenção da data**

- Nenhuma norma federal cria a data; ela nasceu de campanha do comércio.

**Na prática, para conteúdo e SEO**

- Para público de fora do Brasil, a data brasileira precisa ser explicada no texto (12 de junho, não 14 de fevereiro), senão o conteúdo em inglês ou espanhol compete com o Valentine's Day.

Conferido em: 2026-12-18.

### Festas juninas (São João)

**2027:** 2027-06-24 (quinta-feira). **Como calcular:** O dia de São João é fixo, 24 de junho; as festas ocupam o mês de junho e parte de julho.

**Fonte oficial:** [Lei 14.555/2023, art. 1º](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/Lei/L14555.htm)

**Regras de promoção que se aplicam:** [Oferta vincula](#regras-de-promoção), [Publicidade enganosa, inclusive por omissão](#regras-de-promoção), [Sorteio, vale-brinde e concurso com compra precisam de autorização](#regras-de-promoção), [Concurso exclusivamente cultural dispensa autorização](#regras-de-promoção)

**Pontos de atenção da data**

- A Lei 14.555/2023 reconhece as festas e quadrilhas juninas como manifestação da cultura nacional, sem fixar data e sem criar feriado nacional. Há feriados estaduais e municipais no período.

**Na prática, para conteúdo e SEO**

- A busca por São João é regional. Página local com cidade e programação tende a ser mais útil que página nacional genérica (leitura desta lista).

Conferido em: 2026-12-18.

### Dia dos Avós

**2027:** 2027-07-26 (segunda-feira). **Como calcular:** Fixa, 26 de julho, dia de São Joaquim e Sant'Ana no calendário católico.

**Fonte oficial:** nenhuma; não há norma federal que crie esta data

**Regras de promoção que se aplicam:** [Oferta vincula](#regras-de-promoção), [Publicidade enganosa, inclusive por omissão](#regras-de-promoção)

**Pontos de atenção da data**

- Nenhuma lei federal que institua a data foi encontrada.

**Na prática, para conteúdo e SEO**

- Data menor no varejo, útil para conteúdo de relacionamento e para negócios com público mais velho.

Conferido em: 2026-12-18.

### Dia dos Pais

**2027:** 2027-08-08 (domingo). **Como calcular:** Móvel: segundo domingo de agosto. Não coincide com o Father's Day dos Estados Unidos (terceiro domingo de junho).

**Fonte oficial:** nenhuma; não há norma federal que crie esta data

**Regras de promoção que se aplicam:** [Oferta vincula](#regras-de-promoção), [Informação clara na oferta](#regras-de-promoção), [Publicidade enganosa, inclusive por omissão](#regras-de-promoção), [Condições integrais da oferta online](#regras-de-promoção), [Direito de arrependimento](#regras-de-promoção), [Preço anterior comprovável (CONAR)](#regras-de-promoção), [Sorteio, vale-brinde e concurso com compra precisam de autorização](#regras-de-promoção), [Concurso exclusivamente cultural dispensa autorização](#regras-de-promoção), [Dados do cadastro da promoção](#regras-de-promoção)

**Pontos de atenção da data**

- Nenhuma norma federal cria a data; o segundo domingo de agosto é convenção do comércio.

**Na prática, para conteúdo e SEO**

- Como o Dia das Mães, a data muda de dia todo ano. Título com a data exata precisa de revisão anual; o script calcula os próximos anos.

Conferido em: 2026-12-18.

### Dia do Cliente

**2027:** 2027-09-15 (quarta-feira). **Como calcular:** Fixa, 15 de setembro.

**Fonte oficial:** [PL 5985/2019, Senado Federal (em tramitação)](https://www25.senado.leg.br/web/atividade/materias/-/materia/139804)

**Regras de promoção que se aplicam:** [Oferta vincula](#regras-de-promoção), [Publicidade enganosa, inclusive por omissão](#regras-de-promoção), [Afixação de preço e descontos por pagamento](#regras-de-promoção), [Preço anterior comprovável (CONAR)](#regras-de-promoção)

**Pontos de atenção da data**

- Não há lei federal. O projeto que cria o Dia Nacional do Cliente em 15 de setembro (PL 5985/2019) ainda tramitava no Senado na data da conferência. Há leis estaduais e municipais, não conferidas nesta lista.

**Na prática, para conteúdo e SEO**

- Data boa para pedir avaliação honesta a todos os clientes, sem oferecer desconto em troca da avaliação, que as políticas do Google não permitem.

Conferido em: 2026-12-18.

### Dia das Crianças

**2027:** 2027-10-12 (terça-feira). **Como calcular:** Fixa, 12 de outubro, mesmo dia do feriado de Nossa Senhora Aparecida.

**Fonte oficial:** [Decreto 4.867/1924](https://www2.camara.leg.br/legin/fed/decret/1920-1929/decreto-4867-5-novembro-1924-566474-publicacaooriginal-90038-pl.html); [Lei 6.802/1980 (feriado de Nossa Senhora Aparecida)](https://www.planalto.gov.br/ccivil_03/leis/l6802.htm); [Lei 15.261/2025, art. 2º (Dia Nacional das Meninas)](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15261.htm)

**Regras de promoção que se aplicam:** [Oferta vincula](#regras-de-promoção), [Informação clara na oferta](#regras-de-promoção), [Publicidade enganosa, inclusive por omissão](#regras-de-promoção), [Condições integrais da oferta online](#regras-de-promoção), [Direito de arrependimento](#regras-de-promoção), [Preço anterior comprovável (CONAR)](#regras-de-promoção), [Sorteio, vale-brinde e concurso com compra precisam de autorização](#regras-de-promoção), [Publicidade que se aproveita da criança é abusiva](#regras-de-promoção), [Resolução 163 do Conanda](#regras-de-promoção), [Crianças e jovens no código do CONAR](#regras-de-promoção), [ECA Digital: sem perfilamento de criança para anúncio](#regras-de-promoção), [Dados do cadastro da promoção](#regras-de-promoção)

**Pontos de atenção da data**

- O Decreto 4.867/1924 institui a festa da criança em 12 de outubro. O feriado nacional do dia vem da Lei 6.802/1980 (Nossa Senhora Aparecida), não do Dia das Crianças.
- É a data em que mais regras se somam: CDC (art. 37, §2º), Resolução 163 do Conanda, art. 37 do código do CONAR e, nas plataformas digitais, a vedação de perfilamento do ECA Digital.
- A Lei 15.261/2025 instituiu o Dia Nacional das Meninas em 11 de outubro, véspera do Dia das Crianças.

**Na prática, para conteúdo e SEO**

- Escreva para quem compra (pais, avós, responsáveis), não para a criança: nada de pedir que a criança peça o produto.
- Sorteio ou concurso com cadastro de criança soma duas exigências: autorização da SPA e consentimento de um dos pais para os dados (LGPD, art. 14).

Conferido em: 2026-12-18.

### Black Friday

**2027:** 2027-11-26 (sexta-feira). **Como calcular:** Móvel: sexta-feira seguinte ao Dia de Ação de Graças dos Estados Unidos (quarta quinta-feira de novembro). Cai entre 23 e 29 de novembro.

**Fonte oficial:** [Senacon, Black Friday: como identificar descontos enganosos](https://www.gov.br/mj/pt-br/assuntos/noticias/black-friday-saiba-como-identificar-descontos-enganosos); [Senacon, cartilha Black Friday nas compras on-line (2026)](https://www.gov.br/mj/pt-br/assuntos/noticias/senacon-lanca-cartilha-com-orientacoes-para-compras-seguras-na-black-friday)

**Regras de promoção que se aplicam:** [Oferta vincula](#regras-de-promoção), [Informação clara na oferta](#regras-de-promoção), [Publicidade enganosa, inclusive por omissão](#regras-de-promoção), [Limite por cliente e alta de preço](#regras-de-promoção), [Condições integrais da oferta online](#regras-de-promoção), [Direito de arrependimento](#regras-de-promoção), [Afixação de preço e descontos por pagamento](#regras-de-promoção), [Preço anterior comprovável (CONAR)](#regras-de-promoção), [Orientação da Senacon sobre descontos](#regras-de-promoção)

**Pontos de atenção da data**

- Não há norma brasileira própria da Black Friday. Valem o CDC, o Decreto 7.962/2013 e as regras de preço; a Senacon publica orientações todo ano, que não são norma.
- Não existe regra federal de preço anterior (de/por) em lei ou decreto. A prova do preço anterior é exigência do código do CONAR; na lei, o desconto falso cai na publicidade enganosa do CDC.
- Em 2027, o feriado nacional de 20 de novembro (Lei 14.759/2023) cai em um sábado, na semana anterior à Black Friday.

**Na prática, para conteúdo e SEO**

- Guarde registro datado do preço praticado antes da campanha (página, nota fiscal ou captura) para cada item anunciado com redução.
- Contador regressivo e aviso de últimas unidades precisam ser verdadeiros; a cartilha da Senacon de 2026 alerta o consumidor sobre os dois.

Conferido em: 2026-12-18.

### Cyber Monday

**2027:** 2027-11-29 (segunda-feira). **Como calcular:** Móvel: segunda-feira seguinte à Black Friday.

**Fonte oficial:** nenhuma; não há norma federal que crie esta data

**Regras de promoção que se aplicam:** [Oferta vincula](#regras-de-promoção), [Publicidade enganosa, inclusive por omissão](#regras-de-promoção), [Condições integrais da oferta online](#regras-de-promoção), [Direito de arrependimento](#regras-de-promoção), [Preço anterior comprovável (CONAR)](#regras-de-promoção)

**Pontos de atenção da data**

- Convenção do comércio eletrônico, sem norma brasileira. Valem as mesmas regras da Black Friday.

**Na prática, para conteúdo e SEO**

- Se a oferta da Black Friday for prorrogada, o prazo novo precisa aparecer na página; prazo anunciado e não cumprido é oferta descumprida.

Conferido em: 2026-12-18.

### Natal

**2027:** 2027-12-25 (sábado). **Como calcular:** Fixa, 25 de dezembro.

**Fonte oficial:** [Lei 662/1949, art. 1º (redação da Lei 10.607/2002)](https://www.planalto.gov.br/ccivil_03/leis/l0662.htm)

**Regras de promoção que se aplicam:** [Oferta vincula](#regras-de-promoção), [Informação clara na oferta](#regras-de-promoção), [Publicidade enganosa, inclusive por omissão](#regras-de-promoção), [Limite por cliente e alta de preço](#regras-de-promoção), [Condições integrais da oferta online](#regras-de-promoção), [Direito de arrependimento](#regras-de-promoção), [Afixação de preço e descontos por pagamento](#regras-de-promoção), [Preço anterior comprovável (CONAR)](#regras-de-promoção), [Sorteio, vale-brinde e concurso com compra precisam de autorização](#regras-de-promoção), [Concurso exclusivamente cultural dispensa autorização](#regras-de-promoção), [Promoção sem autorização tem multa](#regras-de-promoção), [Publicidade que se aproveita da criança é abusiva](#regras-de-promoção), [Resolução 163 do Conanda](#regras-de-promoção), [Crianças e jovens no código do CONAR](#regras-de-promoção), [ECA Digital: sem perfilamento de criança para anúncio](#regras-de-promoção), [Dados do cadastro da promoção](#regras-de-promoção)

**Pontos de atenção da data**

- Feriado nacional pela Lei 662/1949. A véspera (24 de dezembro) não é feriado por lei.
- Prazo de entrega prometido para antes do Natal integra a oferta; a orientação da Senacon lembra que o prazo de entrega faz parte do que foi ofertado.

**Na prática, para conteúdo e SEO**

- Brinquedo é a categoria em que a publicidade infantil pesa mais no Natal: as regras do Dia das Crianças valem também aqui.
- Página de presentes com data-limite de entrega por região, atualizada na própria página, responde à dúvida mais comum da época e evita oferta descumprida (leitura desta lista).

Conferido em: 2026-12-18.
<!-- END:details -->

## Avaliados e deixados de fora

Datas, normas e afirmações que foram pesquisadas mas não entraram na
lista, normas que guias ainda citam mas que foram revogadas e tudo o que
não pôde ser confirmado em fonte oficial, com o motivo.

<!-- BEGIN:excluded -->
| Item | Por que ficou de fora |
|---|---|
| Semana do Brasil | Campanha do governo federal de 2019 a 2022 com página no gov.br, sem norma que a institua. Fica fora por não ter regra nem data fixada. |
| Dia do Cliente como lei federal | Guias citam o 15 de setembro como data oficial. O PL 5985/2019 ainda tramitava no Senado na conferência; a data está na lista como convenção. |
| Dia dos Pais oficializado por decreto | Uma reportagem atribui a oficialização a um decreto; nenhum decreto foi encontrado no Planalto nem na Câmara. A data está na lista como convenção. |
| Regra federal de preço anterior (de/por) | Procurada no Decreto 5.903/2006, na Lei 10.962/2004 e na Lei 13.455/2017, que não tratam do assunto. Não foi encontrada norma federal específica; a exigência de prova do preço anterior está no código do CONAR. |
| Portaria de feriados e pontos facultativos de 2027 | Ainda não publicada pelo Ministério da Gestão na data da conferência (a de 2026 saiu no fim de dezembro de 2025). Os pontos facultativos de Carnaval e véspera de fim de ano ficam sem confirmação para 2027. |
| Dia do Professor (Decreto 52.682/1963) | O decreto declara o 15 de outubro feriado escolar, e a página do Planalto não confirma se segue em vigor. A data tem pouco uso no varejo e ficou fora desta versão. |
| Volumes de busca por data | Nenhum volume de busca foi publicado: não há fonte pública, oficial e datada com esse número por data no Brasil. Número de ferramenta privada não entra. |
<!-- END:excluded -->

## Perguntas frequentes

**Existe lei brasileira para a Black Friday?**
Não. Nenhuma norma federal cria ou regula a Black Friday. Valem o Código
de Defesa do Consumidor, o decreto do comércio eletrônico e as regras de
exibição de preços, como em qualquer outro dia, e a Senacon publica
orientações anuais que não são norma.

**A lei exige mostrar o preço anterior em uma promoção?**
Não foi encontrada lei ou decreto federal com regra sobre o preço
anterior. O código do CONAR exige que o anunciante consiga provar a
redução de preço anunciada e, no varejo, que mostre o preço antigo e o
novo, salvo quando a redução for em percentual. Pela lei, um desconto
falso é publicidade enganosa.

**Sorteio em rede social precisa de autorização?**
Se a participação depender de uma compra, ou se o prêmio for sorteado,
sim: é uma promoção comercial pela Lei 5.768/1971 e precisa de
autorização da SPA. Um concurso exclusivamente cultural ou artístico é
dispensado.

**Posso anunciar diretamente para crianças no Dia das Crianças?**
O Código de Defesa do Consumidor trata como abusiva qualquer publicidade
que se aproveite da deficiência de julgamento da criança, a Resolução 163
do Conanda lista as práticas que considera abusivas, o código do CONAR
proíbe apelos imperativos de compra dirigidos a crianças e o ECA Digital
proíbe criar perfis de crianças para anúncios.

**Posso usar esta lista com meus clientes?**
Sim, inclusive para fins comerciais, desde que você dê o crédito da
fonte (CC BY 4.0).

## Limitações

- Isto não é consultoria jurídica e não substitui a leitura da norma
  nem a consulta a um advogado.
- O site do CONAR recusou acesso automatizado na data da conferência. As
  regras do CONAR (art. 27, §3, Anexo F e art. 37) foram lidas em uma
  cópia arquivada da página oficial do código do CONAR, datada de 25 de
  novembro de 2025.
- O prazo de 40 a 120 dias para promoções com prêmio vem da página
  oficial da SPA. O texto da Portaria SEAE/ME 7.638/2022 não foi aberto
  no Diário Oficial; um grupo de trabalho da SPA estava revisando a
  portaria em 2026.
- A portaria federal de 2027 sobre pontos facultativos ainda não tinha
  sido publicada.
- Os Decretos 21.366/1932 e 4.867/1924 não mostram revogação nas páginas
  oficiais, que também não afirmam que estão em vigor.
- A ausência de norma para as datas de convenção vem de buscas em sites
  oficiais, não de um levantamento jurídico exaustivo. Leis estaduais e
  municipais não foram conferidas.
- Nenhum volume de busca é informado: não há fonte pública, oficial e
  datada para esse dado.

## Método

1. Cada data foi consultada em fonte oficial: Planalto, Câmara dos
   Deputados e Senado para leis e decretos, gov.br para a SPA, a Senacon
   e o Conanda. Matérias de imprensa serviram só para achar o número das
   normas, nunca como fonte de regra.
2. As datas de 2027 foram calculadas pelo `scripts/build.py` (algoritmo
   gregoriano da Páscoa e enésimo dia da semana de um mês) e conferidas
   à mão em um calendário.
3. Cada regra de promoção foi lida no texto oficial, com o artigo.
4. O que não pôde ser confirmado em fonte oficial ficou de fora ou foi
   escrito em linguagem cautelosa, e está listado em
   [Avaliados e deixados de fora](#avaliados-e-deixados-de-fora) ou em
   [Limitações](#limitações).
5. As notas práticas para conteúdo e SEO são a leitura do autor.

Última conferência: 2026-12-18.

## Formatos de arquivo

| Arquivo | O que contém |
|---|---|
| [`data/calendario.json`](data/calendario.json) | A fonte única: datas, regra de cada data, regras de promoção, notas nos três idiomas e a lista do que ficou de fora |
| [`data/datas.csv`](data/datas.csv) | Uma linha por data, gerada a partir do JSON |
| [`data/regras.csv`](data/regras.csv) | Uma linha por regra de promoção, gerada a partir do JSON |
| [`data/calendario-2027.ics`](data/calendario-2027.ics) | Eventos de dia inteiro para 2027, para importar no Google Agenda, no Outlook ou no Calendário da Apple |

Para mudar a lista, edite o JSON e rode:

```
python scripts/build.py
```

Para ver as datas de outro ano a partir das mesmas regras:

```
python scripts/build.py --year 2028
```

O GitHub Actions roda `python scripts/build.py --check` a cada push e
pull request, e falha se uma data do JSON for diferente da data que a
regra dela dá, ou se os CSVs, o arquivo `.ics` ou os READMEs estiverem
desatualizados.

## Repositórios relacionados

Outros repositórios de código aberto do mesmo autor:

- [publicidade-setores-regulados](https://github.com/LucasFerrazSEO/publicidade-setores-regulados): regras de publicidade dos setores regulados no Brasil (medicamentos, alimentos, bebidas alcoólicas, apostas, crédito e outros), útil quando uma campanha sazonal vende um produto regulado.
- [obrigacoes-legais-site-lgpd-ecommerce](https://github.com/LucasFerrazSEO/obrigacoes-legais-site-lgpd-ecommerce): exigências legais para o site de uma empresa brasileira (decreto do comércio eletrônico, Código de Defesa do Consumidor, LGPD e cookies), a base sobre a qual a página de uma promoção se apoia.
- [publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas): regras de publicidade dos conselhos profissionais brasileiros, para clínicas, escritórios de advocacia e outras profissões regulamentadas que fazem campanhas sazonais.
- [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists): 20 checklists verificáveis para criar e manter sites, com cada item ligado à documentação primária.

## Como contribuir

Correções, datas criadas por uma norma nova, mudanças publicadas por um
órgão regulador e sugestões de datas para incluir são bem-vindas. Veja o
[CONTRIBUTING.pt-BR.md](CONTRIBUTING.pt-BR.md) para os critérios e o
formato.

## Autor

[Lucas Ferraz](https://lucasferraz.com) é especialista em SEO, desenvolvimento de sites e Generative Engine Optimization e fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licença

O conteúdo da lista (tabelas, notas, CSV, JSON e o arquivo `.ics`) está
licenciado sob
[Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.pt_BR),
veja [LICENSE](LICENSE). O script está sob a licença MIT, veja
[LICENSE-CODE](LICENSE-CODE). As normas pertencem aos órgãos que as
publicam.
