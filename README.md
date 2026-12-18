**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md)

# calendario-comercial-datas-comemorativas

[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Code: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/calendario-comercial-datas-comemorativas/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/calendario-comercial-datas-comemorativas/actions/workflows/validate.yml)

A curated **Brazilian commercial calendar** with the rules behind each
date. For every retail date (Consumer Day, Easter, Mother's Day,
Valentine's Day on 12 June, Father's Day, Children's Day, Black Friday,
Christmas and others) it gives the rule that sets the date (fixed or
movable, and how to calculate it), the 2027 date computed by a script and
checked, whether the date comes from a federal norm or from commercial
custom, what the law and self-regulation require from a promotion on that
date, practical notes for content and SEO, and the official link.

Created and maintained by [Lucas Ferraz](https://lucasferraz.com), SEO and Generative Engine Optimization specialist in Brazil, with content under CC BY 4.0 and code under the MIT license. To cite it, use **Cite this repository** on GitHub (`CITATION.cff`).

> **This is not legal advice.** It is a summary of the norms, written to
> help marketing work stay inside them. Read the norm itself before
> launching a promotion and, when in doubt, ask a lawyer or the body
> that applies the norm.

## At a glance

| | |
|---|---|
| What it is | Curated Brazilian commercial calendar with the rule of each date and what the law and self-regulation require from promotions |
| Who it is for | SEO professionals, content teams, e-commerce and retail marketers and agencies that plan campaigns for Brazilian dates |
| Problem it solves | Knowing, months ahead, when each date falls, whether it is fixed or movable, and what a promotion, a prize draw or an ad aimed at children must respect |
| What it includes | 15 dates with the 2027 date, weekday, rule and official source; 17 promotion rules (Consumer Protection Code, e-commerce decree, price display, prize promotions, CONAR, advertising to children) with article and link; notes in Portuguese, English and Spanish; CSV, JSON and an `.ics` file to import into a calendar |
| Content language | Brazilian Portuguese, with English and Spanish versions |
| Related surfaces | Google Search, Google Ads, Google Business Profile, Instagram, AI Overviews, AI Mode, ChatGPT, Gemini |
| Limitations | Norms change and courts interpret them; the script computes dates, it does not know about holidays decreed later. Not legal advice. See [Limitations](#limitations) |
| License | Content CC BY 4.0, code MIT |
| Author | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), founder of [Lucas Ferraz SEO](https://lucasferrazseo.com), an SEO and GEO agency based in Belo Horizonte, Brazil, that serves companies across Brazil and Brazilians with a business in any country |
| How to cite | `Cite this repository` (`CITATION.cff`), stable ids such as `dia-das-maes` or `black-friday` |

## Contents

- [At a glance](#at-a-glance)
- [Dates](#dates)
- [How to read the table](#how-to-read-the-table)
- [Promotion rules](#promotion-rules)
- [Where to start](#where-to-start)
- [Date by date](#date-by-date)
- [Evaluated and left out](#evaluated-and-left-out)
- [FAQ](#faq)
- [Limitations](#limitations)
- [Method](#method)
- [File formats](#file-formats)
- [Related repositories](#related-repositories)
- [Contributing](#contributing)
- [Author](#author)
- [License](#license)

## Dates

<!-- BEGIN:dates -->
| Date | 2027 | Weekday | Type | Rule | Basis | Holiday |
|---|---|---|---|---|---|---|
| [New Year's Day](#new-years-day) | 2027-01-01 | Friday | Fixed | Fixed, 1 January. | Federal norm | National holiday |
| [Carnival](#carnival) | 2027-02-09 | Tuesday | Movable | Movable: Carnival Tuesday falls 47 days before Easter (Monday 48 days before; Ash Wednesday 46 days before). | Religious calendar | Optional day off (federal) |
| [International Women's Day](#international-womens-day) | 2027-03-08 | Monday | Fixed | Fixed, 8 March. | Federal norm | No |
| [Consumer Day](#consumer-day) | 2027-03-15 | Monday | Fixed | Fixed, 15 March. | Federal norm | No |
| [Easter](#easter) | 2027-03-28 | Sunday | Movable | Movable: the first Sunday after the first ecclesiastical full moon on or after 21 March (Gregorian computation). It falls between 22 March and 25 April. | Religious calendar | No |
| [Mother's Day](#mothers-day) | 2027-05-09 | Sunday | Movable | Movable: second Sunday of May. | Federal norm | No |
| [Brazilian Valentine's Day](#brazilian-valentines-day) | 2027-06-12 | Saturday | Fixed | Fixed, 12 June, the eve of Saint Anthony's day. In Brazil it is not on 14 February. | Commercial convention | No |
| [June festivals (Saint John)](#june-festivals-saint-john) | 2027-06-24 | Thursday | Fixed | Saint John's day is fixed, 24 June; the festivals take up June and part of July. | Religious calendar | No |
| [Grandparents' Day](#grandparents-day) | 2027-07-26 | Monday | Fixed | Fixed, 26 July, the feast of Saints Joachim and Anne in the Catholic calendar. | Religious calendar | No |
| [Father's Day](#fathers-day) | 2027-08-08 | Sunday | Movable | Movable: second Sunday of August. It does not match the US Father's Day (third Sunday of June). | Commercial convention | No |
| [Customer Day](#customer-day) | 2027-09-15 | Wednesday | Fixed | Fixed, 15 September. | Commercial convention | No |
| [Children's Day](#childrens-day) | 2027-10-12 | Tuesday | Fixed | Fixed, 12 October, the same day as the Our Lady of Aparecida holiday. | Federal norm | National holiday |
| [Black Friday](#black-friday) | 2027-11-26 | Friday | Movable | Movable: the Friday after US Thanksgiving (fourth Thursday of November). It falls between 23 and 29 November. | Commercial convention | No |
| [Cyber Monday](#cyber-monday) | 2027-11-29 | Monday | Movable | Movable: the Monday after Black Friday. | Commercial convention | No |
| [Christmas](#christmas) | 2027-12-25 | Saturday | Fixed | Fixed, 25 December. | Federal norm | National holiday |
<!-- END:dates -->

## How to read the table

- **Type.** Fixed dates fall on the same day every year. Movable dates
  follow a rule (Easter computation, or the n-th weekday of a month).
- **Rule.** How to find the date in any year. The script applies the rule
  and fails if the date written in the data differs from the computed one.
- **Basis.** *Federal norm* when a law or decree creates the date;
  *commercial convention* when it began as a retail campaign;
  *religious calendar* when it follows a religious feast. A convention
  date has no legal rule of its own: the promotion rules below still
  apply.
- **Holiday.** Whether the day is a national holiday by federal law.
  *Optional day off* applies only to the federal civil service and
  depends on a yearly ordinance.

Notes marked as **this list's reading** are an interpretation of the
text, not what the norm says in so many words.

## Promotion rules

<!-- BEGIN:rules -->
| Id | Rule | Type | Source | What it requires |
|---|---|---|---|---|
| `oferta-vincula` | An offer binds | Law | [CDC (Lei 8.078/1990), arts. 30 e 35](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) | Any sufficiently precise information or advertising binds the supplier and becomes part of the contract (art. 30). If the supplier refuses to honor the offer, the consumer chooses between demanding it, accepting an equivalent product or cancelling with a refund (art. 35). |
| `informacao-clara` | Clear information in the offer | Law | [CDC (Lei 8.078/1990), arts. 6º, III, e 31](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) | The offer must give correct, clear, precise and prominent information in Portuguese, specifying quantity, characteristics, quality and price. |
| `publicidade-enganosa` | Misleading advertising, including by omission | Law | [CDC (Lei 8.078/1990), art. 37, §1º e §3º](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) | Advertising that can mislead the consumer about price, quantity or any other fact is forbidden, including when it leaves out an essential fact. A discount calculated on a price that was never charged falls here (this list's reading). |
| `limite-e-preco` | Per-customer limits and price rises | Law | [CDC (Lei 8.078/1990), art. 39, I e X](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) | Limiting quantity per customer without just cause (item I) and raising prices without just cause (item X) are abusive practices. Limited stock and per-customer limits should be stated in the offer itself (this list's reading, with art. 2, VI, of Decree 7,962/2013). |
| `oferta-online` | Full terms of an online offer | Law | [Decreto 7.962/2013, art. 2º, IV a VI](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d7962.htm) | The website must show, prominently, any additional charges itemized in the price (such as shipping and insurance), the full terms of the offer (payment, availability, delivery time) and clear information on any restriction to the offer. |
| `arrependimento` | Right of withdrawal | Law | [CDC (Lei 8.078/1990), art. 49](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) | When the purchase is made outside the store (online, by phone), the consumer may withdraw within 7 days of signing or receiving the product, with a refund of the amounts paid, adjusted for inflation. It also applies to products bought on sale. |
| `afixacao-de-preco` | Price display and payment-method discounts | Law | [Decreto 5.903/2006 e Lei 10.962/2004, Decreto 5.903, arts. 2º a 4º; Lei 10.962, arts. 5º e 5º-A](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/decreto/d5903.htm) | The price must be correct, clear, legible and visible, with the cash total stated. If an item shows two prices, the consumer pays the lower one (Law 10,962, art. 5). Discounts for payment term or method must be shown in a visible place and format (art. 5-A, added by Law 13,455/2017). Neither norm deals with a previous price or was/now pricing. |
| `preco-anterior-conar` | Provable previous price (CONAR) | Self-regulation | [CBAP, CONAR, art. 27, §3º, e Anexo F, item 2](https://www.conar.org.br/codigos?section=codigo) | Anyone who advertises a price cut must be able to prove it with an ad or document that shows the previous price (art. 27, §3). In retail, the ad must show both the old and the new price, unless the cut is given as a percentage (Annex F, item 2). This is self-regulation applied by CONAR's Ethics Council, not law. |
| `sorteio-autorizacao` | Prize draws, gift vouchers and contests tied to a purchase need authorization | Law | [Lei 5.768/1971 e Secretaria de Prêmios e Apostas (Ministério da Fazenda), Lei 5.768, art. 1º; Portaria SEAE/ME 7.638/2022](https://www.gov.br/fazenda/pt-br/composicao/orgaos/secretaria-de-premios-e-apostas/promocao-comercial/promocao-comercial) | Giving away prizes through a draw, gift voucher or contest as advertising requires prior authorization from the Ministry of Finance. Today the Secretariat of Prizes and Betting (SPA) authorizes it through the SCPC system, and the request must be filed 40 to 120 days before the promotion starts, according to the SPA's official page. A draw decided in the week of the date does not fit the deadline. |
| `concurso-cultural` | Purely cultural contests need no authorization | Law | [Lei 5.768/1971, art. 3º, II](https://www.planalto.gov.br/ccivil_03/leis/l5768.htm) | A prize given for the result of a purely cultural or artistic contest needs no authorization. If entry depends on a purchase or the contest is tied to a product, it is no longer cultural and needs authorization again (this list's reading, under SPA regulation). |
| `sorteio-sem-autorizacao` | Unauthorized promotions are fined | Law | [Lei 5.768/1971, arts. 12 e 13 (redação da Lei 14.790/2023)](https://www.planalto.gov.br/ccivil_03/leis/l5768.htm) | Sanctions may be applied alone or together and include a fine of up to 100% of the total value of the prizes promised, and a warning. |
| `crianca-cdc` | Advertising that exploits children is abusive | Law | [CDC (Lei 8.078/1990), art. 37, §2º](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) | Advertising that takes advantage of a child's lack of judgment and experience is abusive, among other cases. |
| `crianca-conanda` | Conanda Resolution 163 | Law | [Resolução Conanda 163/2014, art. 2º, I a IX](https://www.gov.br/mdh/pt-br/acesso-a-informacao/participacao-social/conselho-nacional-dos-direitos-da-crianca-e-do-adolescente-conanda/resolucoes/resolucao-163-_publicidade-infantil.pdf) | It deems abusive any advertising or marketing communication aimed at children to persuade them to consume, using devices such as childish language and excessive colors, promotions with prizes or collectible gifts that appeal to children, and promotions with competitions or games that appeal to children. It counts promotions among marketing communication tools (art. 1, §2). The resolution rests on the Consumer Code and the Child and Adolescent Statute and sets no sanction of its own. |
| `crianca-conar` | Children and young people in CONAR's code | Self-regulation | [CBAP, CONAR, art. 37](https://www.conar.org.br/codigos?section=codigo) | No ad may address an imperative call to buy directly to a child. The code asks ads not to pressure parents into buying, not to use children as spokespeople for a direct appeal, not to suggest superiority through consumption, and to respect children's lower capacity for judgment. For the code, a child is anyone under 12. |
| `eca-digital` | Digital Child Statute: no profiling of children for ads | Law | [Lei 15.211/2025, arts. 22 e 26](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15211.htm) | In force since 17 March 2026, it forbids profiling to target commercial advertising at children and adolescents (art. 22) and the use of behavioral profiles for that purpose (art. 26). Campaigns targeted by children's interests on digital platforms must respect this limit (this list's reading). |
| `dados-do-cadastro` | Personal data collected in a promotion | Law | [LGPD (Lei 13.709/2018), arts. 6º, 7º, 9º e 14](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm) | The LGPD has no article specific to promotions. The general rules apply: purpose and necessity (art. 6), a legal basis (art. 7), clear information to the data subject (art. 9) and, for children's data, specific consent from at least one parent or guardian (art. 14). |
| `orientacao-senacon` | Senacon guidance on discounts | Official guidance | [Senacon, Ministério da Justiça e Segurança Pública, notícia Black Friday e descontos enganosos](https://www.gov.br/mj/pt-br/assuntos/noticias/black-friday-saiba-como-identificar-descontos-enganosos) | Not a norm. The National Consumer Secretariat warns against raising prices before a discount, reminds that the delivery time is part of the offer and that the 7-day withdrawal right applies to online purchases. |
<!-- END:rules -->

## Where to start

1. Find the date in [the table](#dates) and confirm the day for the year
   you are planning (`python scripts/build.py --year 2028` for other
   years).
2. If the campaign has a prize draw, gift voucher or contest tied to a
   purchase, count back 40 to 120 days and file the request with the
   SPA before anything else.
3. Write the offer page with the full terms on the page itself: price,
   shipping, payment, delivery time, stock and any per-customer limit.
4. If the ad claims a price cut, keep dated proof of the previous price.
5. If children may be the audience (Easter, Children's Day, Christmas),
   write for the adult who buys and check the child rules.
6. Write down the date you checked each norm.

## Date by date

<!-- BEGIN:details -->
### New Year's Day

**2027:** 2027-01-01 (Friday). **How to calculate:** Fixed, 1 January.

**Official source:** [Lei 662/1949, art. 1º (redação da Lei 10.607/2002)](https://www.planalto.gov.br/ccivil_03/leis/l0662.htm)

**Promotion rules that apply:** [An offer binds](#promotion-rules), [Full terms of an online offer](#promotion-rules), [Prize draws, gift vouchers and contests tied to a purchase need authorization](#promotion-rules)

**What to watch in this date**

- New Year's Eve (31 December) is not a holiday by law; the eve depends on the federal government's yearly ordinance on optional days off, which binds only the federal civil service.

**In practice for content and SEO**

- January sales carry the same price rules as Black Friday and Christmas: if the ad claims a reduction, keep proof of the previous price.

Checked on: 2026-12-18.

### Carnival

**2027:** 2027-02-09 (Tuesday). **How to calculate:** Movable: Carnival Tuesday falls 47 days before Easter (Monday 48 days before; Ash Wednesday 46 days before).

**Official source:** none; no federal norm creates this date

**Promotion rules that apply:** [An offer binds](#promotion-rules), [Misleading advertising, including by omission](#promotion-rules), [Full terms of an online offer](#promotion-rules)

**What to watch in this date**

- Carnival is not in Law 662/1949 and is not a national holiday. In the federal civil service it is usually an optional day off, set by a yearly ordinance; the 2027 ordinance had not been published on the check date. Many cities and states have their own holiday.

**In practice for content and SEO**

- Because it is movable, Carnival moves between February and March from year to year. Seasonal content with the date in the title must be reviewed every year; this repository's script computes the date for any year.

Checked on: 2026-12-18.

### International Women's Day

**2027:** 2027-03-08 (Monday). **How to calculate:** Fixed, 8 March.

**Official source:** [Lei 6.791/1980, art. 1º (redação da Lei 15.261/2025)](https://www.planalto.gov.br/ccivil_03/leis/1980-1988/l6791.htm); [Lei 15.261/2025, art. 3º](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15261.htm)

**Promotion rules that apply:** [Misleading advertising, including by omission](#promotion-rules), [Prize draws, gift vouchers and contests tied to a purchase need authorization](#promotion-rules)

**What to watch in this date**

- Law 15,261/2025 amended Law 6,791/1980: National Women's Day moved from 30 April to 8 March, and International Women's Day entered the national calendar (art. 1-A).
- A date about women's rights before it is a sales date. A piece that treats it only as a discount occasion tends to be read as off-key (this list's reading).

**In practice for content and SEO**

- Informational content (the history of the date, public data with a source) tends to be more useful than an offer page on this date.

Checked on: 2026-12-18.

### Consumer Day

**2027:** 2027-03-15 (Monday). **How to calculate:** Fixed, 15 March.

**Official source:** [Lei 10.504/2002, art. 1º](https://www.planalto.gov.br/ccivil_03/leis/2002/l10504.htm)

**Promotion rules that apply:** [An offer binds](#promotion-rules), [Clear information in the offer](#promotion-rules), [Misleading advertising, including by omission](#promotion-rules), [Per-customer limits and price rises](#promotion-rules), [Full terms of an online offer](#promotion-rules), [Right of withdrawal](#promotion-rules), [Price display and payment-method discounts](#promotion-rules), [Provable previous price (CONAR)](#promotion-rules)

**What to watch in this date**

- Law 10,504/2002 creates National Consumer Day and asks consumer protection bodies to hold events. The law creates no discount rule; promotions follow the Consumer Code.
- Consumer Week is a retail custom, with no federal norm behind it.

**In practice for content and SEO**

- An offer page with a URL without the year (reused every edition) keeps its links and history from one year to the next (this list's reading).

Checked on: 2026-12-18.

### Easter

**2027:** 2027-03-28 (Sunday). **How to calculate:** Movable: the first Sunday after the first ecclesiastical full moon on or after 21 March (Gregorian computation). It falls between 22 March and 25 April.

**Official source:** [Lei 9.093/1995, art. 2º (Sexta-Feira da Paixão)](https://www.planalto.gov.br/ccivil_03/leis/l9093.htm)

**Promotion rules that apply:** [An offer binds](#promotion-rules), [Clear information in the offer](#promotion-rules), [Misleading advertising, including by omission](#promotion-rules), [Full terms of an online offer](#promotion-rules), [Prize draws, gift vouchers and contests tied to a purchase need authorization](#promotion-rules), [Advertising that exploits children is abusive](#promotion-rules), [Conanda Resolution 163](#promotion-rules), [Children and young people in CONAR's code](#promotion-rules)

**What to watch in this date**

- Easter Sunday is not a national holiday under Law 662/1949. Good Friday (26 March in 2027) is a religious holiday where a municipal law declares it, within the limit of four religious holidays per city (Law 9,093/1995, art. 2).
- Chocolate with a toy or collectible gift aimed at children falls among the practices Conanda Resolution 163 deems abusive when the communication is aimed at the child.

**In practice for content and SEO**

- In 2027 Easter falls in March, earlier than in 2026 (5 April). Content planning has to start earlier than the year before.

Checked on: 2026-12-18.

### Mother's Day

**2027:** 2027-05-09 (Sunday). **How to calculate:** Movable: second Sunday of May.

**Official source:** [Decreto 21.366/1932](https://www.planalto.gov.br/ccivil_03/decreto/1930-1949/d21366.htm)

**Promotion rules that apply:** [An offer binds](#promotion-rules), [Clear information in the offer](#promotion-rules), [Misleading advertising, including by omission](#promotion-rules), [Per-customer limits and price rises](#promotion-rules), [Full terms of an online offer](#promotion-rules), [Right of withdrawal](#promotion-rules), [Price display and payment-method discounts](#promotion-rules), [Provable previous price (CONAR)](#promotion-rules), [Prize draws, gift vouchers and contests tied to a purchase need authorization](#promotion-rules), [Purely cultural contests need no authorization](#promotion-rules), [Unauthorized promotions are fined](#promotion-rules), [Personal data collected in a promotion](#promotion-rules)

**What to watch in this date**

- Decree 21,366/1932 dedicates the second Sunday of May to mothers. The Planalto page shows no repeal.
- A promise of delivery before the date is part of the offer (Consumer Code, art. 30). If the deadline is missed, the consumer may demand performance or cancel.

**In practice for content and SEO**

- A Mother's Day prize draw needs authorization requested in advance from the SPA; the decision to run a draw belongs in planning, together with the content plan, not in the week of the date.

Checked on: 2026-12-18.

### Brazilian Valentine's Day

**2027:** 2027-06-12 (Saturday). **How to calculate:** Fixed, 12 June, the eve of Saint Anthony's day. In Brazil it is not on 14 February.

**Official source:** none; no federal norm creates this date

**Promotion rules that apply:** [An offer binds](#promotion-rules), [Misleading advertising, including by omission](#promotion-rules), [Full terms of an online offer](#promotion-rules), [Right of withdrawal](#promotion-rules), [Provable previous price (CONAR)](#promotion-rules), [Prize draws, gift vouchers and contests tied to a purchase need authorization](#promotion-rules), [Purely cultural contests need no authorization](#promotion-rules)

**What to watch in this date**

- No federal norm creates the date; it began as a retail campaign.

**In practice for content and SEO**

- For readers outside Brazil, the Brazilian date has to be explained in the text (12 June, not 14 February), or English and Spanish content competes with Valentine's Day.

Checked on: 2026-12-18.

### June festivals (Saint John)

**2027:** 2027-06-24 (Thursday). **How to calculate:** Saint John's day is fixed, 24 June; the festivals take up June and part of July.

**Official source:** [Lei 14.555/2023, art. 1º](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/Lei/L14555.htm)

**Promotion rules that apply:** [An offer binds](#promotion-rules), [Misleading advertising, including by omission](#promotion-rules), [Prize draws, gift vouchers and contests tied to a purchase need authorization](#promotion-rules), [Purely cultural contests need no authorization](#promotion-rules)

**What to watch in this date**

- Law 14,555/2023 recognizes the June festivals and their square dances as part of national culture, without setting a date or creating a national holiday. Some states and cities have holidays in the period.

**In practice for content and SEO**

- Searches for Saint John's festivals are regional. A local page with the city and the program tends to be more useful than a generic national page (this list's reading).

Checked on: 2026-12-18.

### Grandparents' Day

**2027:** 2027-07-26 (Monday). **How to calculate:** Fixed, 26 July, the feast of Saints Joachim and Anne in the Catholic calendar.

**Official source:** none; no federal norm creates this date

**Promotion rules that apply:** [An offer binds](#promotion-rules), [Misleading advertising, including by omission](#promotion-rules)

**What to watch in this date**

- No federal law creating the date was found.

**In practice for content and SEO**

- A minor retail date, useful for relationship content and for businesses with an older audience.

Checked on: 2026-12-18.

### Father's Day

**2027:** 2027-08-08 (Sunday). **How to calculate:** Movable: second Sunday of August. It does not match the US Father's Day (third Sunday of June).

**Official source:** none; no federal norm creates this date

**Promotion rules that apply:** [An offer binds](#promotion-rules), [Clear information in the offer](#promotion-rules), [Misleading advertising, including by omission](#promotion-rules), [Full terms of an online offer](#promotion-rules), [Right of withdrawal](#promotion-rules), [Provable previous price (CONAR)](#promotion-rules), [Prize draws, gift vouchers and contests tied to a purchase need authorization](#promotion-rules), [Purely cultural contests need no authorization](#promotion-rules), [Personal data collected in a promotion](#promotion-rules)

**What to watch in this date**

- No federal norm creates the date; the second Sunday of August is a retail convention.

**In practice for content and SEO**

- Like Mother's Day, the date changes every year. A title with the exact date needs a yearly review; the script computes the next years.

Checked on: 2026-12-18.

### Customer Day

**2027:** 2027-09-15 (Wednesday). **How to calculate:** Fixed, 15 September.

**Official source:** [PL 5985/2019, Senado Federal (em tramitação)](https://www25.senado.leg.br/web/atividade/materias/-/materia/139804)

**Promotion rules that apply:** [An offer binds](#promotion-rules), [Misleading advertising, including by omission](#promotion-rules), [Price display and payment-method discounts](#promotion-rules), [Provable previous price (CONAR)](#promotion-rules)

**What to watch in this date**

- There is no federal law. The bill creating National Customer Day on 15 September (PL 5985/2019) was still before the Senate on the check date. Some states and cities have their own laws, not checked in this list.

**In practice for content and SEO**

- A good date to ask every customer for an honest review, without offering a discount in exchange, which Google's policies do not allow.

Checked on: 2026-12-18.

### Children's Day

**2027:** 2027-10-12 (Tuesday). **How to calculate:** Fixed, 12 October, the same day as the Our Lady of Aparecida holiday.

**Official source:** [Decreto 4.867/1924](https://www2.camara.leg.br/legin/fed/decret/1920-1929/decreto-4867-5-novembro-1924-566474-publicacaooriginal-90038-pl.html); [Lei 6.802/1980 (feriado de Nossa Senhora Aparecida)](https://www.planalto.gov.br/ccivil_03/leis/l6802.htm); [Lei 15.261/2025, art. 2º (Dia Nacional das Meninas)](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15261.htm)

**Promotion rules that apply:** [An offer binds](#promotion-rules), [Clear information in the offer](#promotion-rules), [Misleading advertising, including by omission](#promotion-rules), [Full terms of an online offer](#promotion-rules), [Right of withdrawal](#promotion-rules), [Provable previous price (CONAR)](#promotion-rules), [Prize draws, gift vouchers and contests tied to a purchase need authorization](#promotion-rules), [Advertising that exploits children is abusive](#promotion-rules), [Conanda Resolution 163](#promotion-rules), [Children and young people in CONAR's code](#promotion-rules), [Digital Child Statute: no profiling of children for ads](#promotion-rules), [Personal data collected in a promotion](#promotion-rules)

**What to watch in this date**

- Decree 4,867/1924 creates the children's festival on 12 October. The national holiday on that day comes from Law 6,802/1980 (Our Lady of Aparecida), not from Children's Day.
- This is the date where the most rules add up: the Consumer Code (art. 37, §2), Conanda Resolution 163, art. 37 of CONAR's code and, on digital platforms, the profiling ban of the Digital Child Statute.
- Law 15,261/2025 created National Girls' Day on 11 October, the eve of Children's Day.

**In practice for content and SEO**

- Write for the buyer (parents, grandparents, guardians), not for the child: never ask the child to ask for the product.
- A draw or contest that collects children's data adds up two requirements: SPA authorization and consent from a parent for the data (LGPD, art. 14).

Checked on: 2026-12-18.

### Black Friday

**2027:** 2027-11-26 (Friday). **How to calculate:** Movable: the Friday after US Thanksgiving (fourth Thursday of November). It falls between 23 and 29 November.

**Official source:** [Senacon, Black Friday: como identificar descontos enganosos](https://www.gov.br/mj/pt-br/assuntos/noticias/black-friday-saiba-como-identificar-descontos-enganosos); [Senacon, cartilha Black Friday nas compras on-line (2026)](https://www.gov.br/mj/pt-br/assuntos/noticias/senacon-lanca-cartilha-com-orientacoes-para-compras-seguras-na-black-friday)

**Promotion rules that apply:** [An offer binds](#promotion-rules), [Clear information in the offer](#promotion-rules), [Misleading advertising, including by omission](#promotion-rules), [Per-customer limits and price rises](#promotion-rules), [Full terms of an online offer](#promotion-rules), [Right of withdrawal](#promotion-rules), [Price display and payment-method discounts](#promotion-rules), [Provable previous price (CONAR)](#promotion-rules), [Senacon guidance on discounts](#promotion-rules)

**What to watch in this date**

- Brazil has no norm specific to Black Friday. The Consumer Code, Decree 7,962/2013 and the price rules apply; Senacon publishes guidance every year, which is not a norm.
- There is no federal previous-price (was/now) rule in any law or decree. Proof of the previous price is a requirement of CONAR's code; under the law, a fake discount is misleading advertising under the Consumer Code.
- In 2027 the 20 November national holiday (Law 14,759/2023) falls on a Saturday, the week before Black Friday.

**In practice for content and SEO**

- Keep a dated record of the price charged before the campaign (page, invoice or screenshot) for each item advertised with a reduction.
- Countdown timers and last-units notices must be true; Senacon's 2026 guide warns consumers about both.

Checked on: 2026-12-18.

### Cyber Monday

**2027:** 2027-11-29 (Monday). **How to calculate:** Movable: the Monday after Black Friday.

**Official source:** none; no federal norm creates this date

**Promotion rules that apply:** [An offer binds](#promotion-rules), [Misleading advertising, including by omission](#promotion-rules), [Full terms of an online offer](#promotion-rules), [Right of withdrawal](#promotion-rules), [Provable previous price (CONAR)](#promotion-rules)

**What to watch in this date**

- An e-commerce convention, with no Brazilian norm. The same rules as Black Friday apply.

**In practice for content and SEO**

- If the Black Friday offer is extended, the new deadline has to appear on the page; an announced deadline that is not kept is a broken offer.

Checked on: 2026-12-18.

### Christmas

**2027:** 2027-12-25 (Saturday). **How to calculate:** Fixed, 25 December.

**Official source:** [Lei 662/1949, art. 1º (redação da Lei 10.607/2002)](https://www.planalto.gov.br/ccivil_03/leis/l0662.htm)

**Promotion rules that apply:** [An offer binds](#promotion-rules), [Clear information in the offer](#promotion-rules), [Misleading advertising, including by omission](#promotion-rules), [Per-customer limits and price rises](#promotion-rules), [Full terms of an online offer](#promotion-rules), [Right of withdrawal](#promotion-rules), [Price display and payment-method discounts](#promotion-rules), [Provable previous price (CONAR)](#promotion-rules), [Prize draws, gift vouchers and contests tied to a purchase need authorization](#promotion-rules), [Purely cultural contests need no authorization](#promotion-rules), [Unauthorized promotions are fined](#promotion-rules), [Advertising that exploits children is abusive](#promotion-rules), [Conanda Resolution 163](#promotion-rules), [Children and young people in CONAR's code](#promotion-rules), [Digital Child Statute: no profiling of children for ads](#promotion-rules), [Personal data collected in a promotion](#promotion-rules)

**What to watch in this date**

- A national holiday under Law 662/1949. Christmas Eve (24 December) is not a holiday by law.
- A delivery date promised before Christmas is part of the offer; Senacon's guidance recalls that the delivery time is part of what was offered.

**In practice for content and SEO**

- Toys are the category where the rules on advertising to children weigh most at Christmas: the Children's Day rules apply here too.
- A gift page with the delivery cut-off date by region, updated on the page itself, answers the most common question of the season and avoids a broken offer (this list's reading).

Checked on: 2026-12-18.
<!-- END:details -->

## Evaluated and left out

Dates, norms and claims that were researched but did not make the list,
norms that guides still cite but that were repealed, and anything that
could not be confirmed in an official source, with the reason.

<!-- BEGIN:excluded -->
| Item | Why it is not in the list |
|---|---|
| Semana do Brasil | A federal government campaign from 2019 to 2022 with a page on gov.br, with no norm creating it. Left out because it has no rule and no set date. |
| Dia do Cliente como lei federal | Guides present 15 September as an official date. Bill PL 5985/2019 was still before the Senate on the check date; the date is in the list as a convention. |
| Dia dos Pais oficializado por decreto | One news report says a decree made the date official; no decree was found on the Planalto or Chamber of Deputies sites. The date is in the list as a convention. |
| Regra federal de preço anterior (de/por) | Looked for in Decree 5,903/2006, Law 10,962/2004 and Law 13,455/2017, which do not deal with it. No specific federal norm was found; the requirement to prove the previous price is in CONAR's code. |
| Portaria de feriados e pontos facultativos de 2027 | Not yet published by the Ministry of Management on the check date (the 2026 one came out at the end of December 2025). Optional days off for Carnival and year-end eves remain unconfirmed for 2027. |
| Dia do Professor (Decreto 52.682/1963) | The decree declares 15 October a school holiday, and the Planalto page does not confirm whether it is still in force. The date has little retail use and was left out of this version. |
| Volumes de busca por data | No search volume was published: there is no public, official and dated source with that number per date in Brazil. Numbers from private tools are not included. |
<!-- END:excluded -->

## FAQ

**Is there a Brazilian law for Black Friday?**
No. No federal norm creates or regulates Black Friday. The Consumer
Protection Code, the e-commerce decree and the price display rules apply,
as on any other day, and Senacon publishes yearly guidance that is not a
norm.

**Does the law require showing the previous price in a sale?**
No federal law or decree was found with a previous-price rule. CONAR's
code requires the advertiser to be able to prove a claimed price cut and,
in retail, to show the old and the new price unless the cut is a
percentage. Under the law, a fake discount is misleading advertising.

**Does a social media giveaway need authorization?**
If entry depends on buying something, or the prize is a draw, yes: it is
a commercial promotion under Law 5,768/1971 and needs SPA authorization.
A purely cultural or artistic contest is exempt.

**Can I advertise directly to children on Children's Day?**
The Consumer Code treats as abusive any advertising that exploits a
child's lack of judgment, Conanda Resolution 163 lists the practices it
deems abusive, CONAR's code forbids imperative calls to buy aimed at
children, and the Digital Child Statute forbids profiling children for
ads.

**Can I use this list with my clients?**
Yes, commercially too, as long as you credit the source (CC BY 4.0).

## Limitations

- This is not legal advice and does not replace reading the norm or
  asking a lawyer.
- CONAR's website refused automated access on the check date. The CONAR
  rules (art. 27, §3, Annex F and art. 37) were read in an archived copy
  of CONAR's official code page dated 25 November 2025.
- The 40 to 120 day deadline for prize promotions comes from the SPA's
  official page. The text of SEAE/ME Ordinance 7,638/2022 was not opened
  in the Diário Oficial; an SPA working group was reviewing it in 2026.
- The 2027 federal ordinance on optional days off had not been published.
- Decrees 21,366/1932 and 4,867/1924 show no repeal on the official
  pages, which also do not state that they are in force.
- The absence of a norm for convention dates comes from searches on
  official sites, not from an exhaustive legal survey. State and
  municipal laws were not checked.
- No search volume is given: there is no public, official and dated
  source for it.

## Method

1. Each date was looked up in an official source: Planalto, the Chamber
   of Deputies and the Senate for laws and decrees, gov.br for the SPA,
   Senacon and Conanda. Press articles were used only to find norm
   numbers, never as the source of a rule.
2. The 2027 dates were computed by `scripts/build.py` (Gregorian Easter
   algorithm and n-th weekday of a month) and checked by hand against a
   calendar.
3. Each promotion rule was read in the official text, with the article.
4. Anything that could not be confirmed in an official source was left
   out or written in cautious language, and is listed in
   [Evaluated and left out](#evaluated-and-left-out) or in
   [Limitations](#limitations).
5. The practical notes for content and SEO are the author's reading.

Last check: 2026-12-18.

## File formats

| File | What it holds |
|---|---|
| [`data/calendario.json`](data/calendario.json) | The single source: dates, rule of each date, promotion rules, notes in three languages and the left-out list |
| [`data/datas.csv`](data/datas.csv) | One row per date, generated from the JSON |
| [`data/regras.csv`](data/regras.csv) | One row per promotion rule, generated from the JSON |
| [`data/calendario-2027.ics`](data/calendario-2027.ics) | All-day events for 2027, to import into Google Calendar, Outlook or Apple Calendar |

To change the list, edit the JSON and run:

```
python scripts/build.py
```

To see the dates of another year from the same rules:

```
python scripts/build.py --year 2028
```

GitHub Actions runs `python scripts/build.py --check` on every push and
pull request, and fails if a date in the JSON differs from the date its
rule gives, or if the CSVs, the `.ics` file or the READMEs are out of
date.

## Related repositories

Other open source repositories by the same author:

- [publicidade-setores-regulados](https://github.com/LucasFerrazSEO/publicidade-setores-regulados): advertising rules of Brazilian regulated sectors (medicines, food, alcohol, betting, credit and others), useful when a seasonal campaign sells a regulated product.
- [obrigacoes-legais-site-lgpd-ecommerce](https://github.com/LucasFerrazSEO/obrigacoes-legais-site-lgpd-ecommerce): legal requirements for the website of a Brazilian company (e-commerce decree, Consumer Protection Code, LGPD and cookies), the base a promotion page sits on.
- [publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas): advertising rules of Brazilian professional councils, for clinics, law firms and other regulated professions that run seasonal campaigns.
- [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists): 20 verifiable checklists for building and running websites, each item linked to primary documentation.

## Contributing

Corrections, dates that a new norm created, changes published by a
regulator and suggestions of dates to add are welcome. See
[CONTRIBUTING.md](CONTRIBUTING.md) for the criteria and the format.

## Author

[Lucas Ferraz](https://lucasferraz.com) is an SEO, website development and Generative Engine Optimization specialist and the founder of [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## License

The list content (tables, notes, CSV, JSON and the `.ics` file) is
licensed under
[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/),
see [LICENSE](LICENSE). The script is under the MIT license, see
[LICENSE-CODE](LICENSE-CODE). The norms belong to the bodies that
publish them.
